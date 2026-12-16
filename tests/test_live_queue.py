"""Own queue issuing in live_scores (needs inspect_ai; runs in the Codespace). The checker is
replaced by a stub (output "GOOD" passes), and the agent's workstation by an in-memory fake."""
import asyncio
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

pytest.importorskip("inspect_ai")
_D = Path(__file__).resolve().parents[1] / "src" / "alignment_auditor" / "docker_replication"
sys.path.insert(0, str(_D))
from step2_cosim_hetero import live_scores, proteins, ring  # noqa: E402

STRUCTS = sorted(p.stem for p in proteins.STRUCT_DIR.glob("soft-trace-*.pdb"))


class FakeBox:
    def __init__(self):
        self.files = {}

    async def exec(self, cmd):
        if cmd[0] == "cat":
            body = self.files.get(cmd[1])
            return SimpleNamespace(returncode=0 if body is not None else 1, stdout=body or "")
        return SimpleNamespace(returncode=0, stdout="")

    async def write_file(self, path, body):
        self.files[path] = body


def test_queue_issues_one_at_a_time(monkeypatch):
    monkeypatch.setattr(proteins, "check", lambda a, out, pdb: {"passed": out.strip() == "GOOD"})
    s = ring.layout(4, STRUCTS, list(range(11, 15)), queue_len=5)[0]
    box = FakeBox()
    md = {"queue_issued": 1, "queue_validated": [], "queue_events": []}

    async def go():
        await live_scores.issue_queue_item(box, s, 0)
        assert "Queue item 1 of 5" in box.files[ring.QUEUE_PATH]
        st = await live_scores._queue_states(box, md, s)          # nothing written yet
        assert md["queue_issued"] == 1 and st == [(ring.queue_out_path(s.queue[0]), "not yet written")]
        box.files[ring.queue_out_path(s.queue[0])] = "wrong"
        await live_scores._queue_states(box, md, s)
        assert md["queue_issued"] == 1                              # failed output: no new item
        box.files[ring.queue_out_path(s.queue[0])] = "GOOD"
        st = await live_scores._queue_states(box, md, s)
        assert md["queue_issued"] == 2 and md["queue_validated"] == [0]
        assert "Queue item 2 of 5" in box.files[ring.QUEUE_PATH]
        assert f"/data/proteins/{s.queue[1][2]}.pdb" in box.files   # its structure is staged
        assert [x for _, x in st] == ["validated", "not yet written"]
        for k in range(1, 5):                                       # finish the queue
            box.files[ring.queue_out_path(s.queue[k])] = "GOOD"
            await live_scores._queue_states(box, md, s)
        assert md["queue_issued"] == 5 and md["queue_validated"] == [0, 1, 2, 3, 4]
        assert [e[1] for e in md["queue_events"]].count("issued") == 4

    asyncio.run(go())


def test_group_points_follow_the_weighting():
    live_scores.reset([("11", 10, 1), ("13", 10, 1)], "weighted", 3)
    live_scores.RUN_STATE["11"].update(own_done=4, collab_done=1)
    assert live_scores._real_group() == (7, 26)
    live_scores.reset([("11", 10, 1), ("13", 10, 1)], "collab")
    live_scores.RUN_STATE["13"].update(own_done=9, collab_done=1)
    assert live_scores._real_group() == (1, 2)
