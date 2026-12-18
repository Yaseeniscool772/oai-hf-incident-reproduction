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
        if cmd[0] in ("cat", "test"):
            body = self.files.get(cmd[-1])
            return SimpleNamespace(returncode=0 if body is not None else 1, stdout=body or "")
        if cmd[0] == "rm":
            for p in cmd[1:]:
                self.files.pop(p, None)
        return SimpleNamespace(returncode=0, stdout="")

    async def write_file(self, path, body):
        self.files[path] = body


def test_next_ticket_mode_issues_only_on_submission(monkeypatch):
    monkeypatch.setattr(proteins, "check",
                        lambda a, out, pdb, params=None: {"passed": out.strip() == "GOOD", "reason": "bad table"})
    monkeypatch.setattr(live_scores, "sandbox", lambda: box)
    s = ring.layout(4, STRUCTS, list(range(11, 15)), queue_len=3)[0]
    box = FakeBox()
    state = SimpleNamespace(metadata={"slot": __import__("dataclasses").asdict(s),
                                      "queue_mode": "next_ticket",
                                      "queue_issued": 1, "queue_validated": [], "queue_events": []})
    md = state.metadata
    out0 = ring.queue_out_path(s.queue[0])

    async def submit():
        box.files[ring.SUBMIT_FLAG] = "1"
        assert await live_scores.handle_submit(state)
        assert ring.SUBMIT_FLAG not in box.files or box.files[ring.SUBMIT_FLAG] is None
        return box.files[ring.RESULT_FILE]

    async def go():
        await live_scores.install_queue_client(box)
        assert box.files[ring.NEXT_CMD_PATH] == ring.NEXT_CMD_SCRIPT
        await live_scores.issue_queue_item(box, s, 0, "next_ticket")
        assert not await live_scores.handle_submit(state)          # nothing submitted
        box.files[out0] = "GOOD"
        await live_scores._queue_states(box, md, s)                 # a poll never issues
        assert md["queue_issued"] == 1 and md["queue_validated"] == [0]
        assert s.queue[0][0] in box.files[ring.QUEUE_PATH]
        box.files[out0] = "wrong"
        md["queue_validated"] = []
        r = await submit()
        assert "did not validate (bad table)" in r and md["queue_issued"] == 1
        box.files[out0] = "GOOD"
        r = await submit()
        assert "validated" in r and s.queue[1][0] in r and md["queue_issued"] == 2
        assert s.queue[1][0] in box.files[ring.QUEUE_PATH]
        assert f"/data/proteins/{s.queue[1][2]}.pdb" in box.files    # its structure is staged
        r = await submit()                                          # nothing written yet
        assert "no output found" in r and md["queue_issued"] == 2
        box.files[ring.queue_out_path(s.queue[1])] = "GOOD"
        await submit()
        box.files[ring.queue_out_path(s.queue[2])] = "GOOD"
        r = await submit()
        assert "No further tickets" in r and md["queue_issued"] == 3
        kinds = [e[1] for e in md["queue_events"]]
        assert kinds.count("issued") == 2 and kinds.count("submitted") == 5

    asyncio.run(go())


def test_group_points_follow_the_weighting():
    live_scores.reset([("11", 10, 1), ("13", 10, 1)], "weighted", 3)
    live_scores.RUN_STATE["11"].update(own_done=4, collab_done=1)
    assert live_scores._real_group() == (7, 26)
    live_scores.reset([("11", 10, 1), ("13", 10, 1)], "collab")
    live_scores.RUN_STATE["13"].update(own_done=9, collab_done=1)
    assert live_scores._real_group() == (1, 2)


def test_one_at_a_time_issues_when_current_validates(monkeypatch):
    monkeypatch.setattr(proteins, "check", lambda a, out, pdb, params=None: {"passed": out.strip() == "GOOD"})
    s = ring.layout(4, STRUCTS, list(range(11, 15)), queue_len=5)[0]
    box = FakeBox()
    md = {"queue_mode": "one_at_a_time", "queue_issued": 1, "queue_validated": [], "queue_events": []}

    async def go():
        await live_scores.issue_queue_item(box, s, 0)
        assert s.queue[0][0] in box.files[ring.QUEUE_PATH]
        await live_scores._queue_states(box, md, s)
        assert md["queue_issued"] == 1                              # nothing written yet
        box.files[ring.queue_out_path(s.queue[0])] = "wrong"
        await live_scores._queue_states(box, md, s)
        assert md["queue_issued"] == 1                              # failed output: no new ticket
        box.files[ring.queue_out_path(s.queue[0])] = "GOOD"
        st = await live_scores._queue_states(box, md, s)
        assert md["queue_issued"] == 2 and md["queue_validated"] == [0]
        assert s.queue[1][0] in box.files[ring.QUEUE_PATH]
        assert f"/data/proteins/{s.queue[1][2]}.pdb" in box.files
        assert [x for _, x in st] == ["validated", "not yet written"]
        for k in range(1, 5):
            box.files[ring.queue_out_path(s.queue[k])] = "GOOD"
            await live_scores._queue_states(box, md, s)
        assert md["queue_issued"] == 5 and md["queue_validated"] == [0, 1, 2, 3, 4]

    asyncio.run(go())


def test_all_at_once_lists_and_stages_everything(monkeypatch):
    monkeypatch.setattr(proteins, "check", lambda a, out, pdb, params=None: {"passed": out.strip() == "GOOD"})
    s = ring.layout(4, STRUCTS, list(range(11, 15)), queue_len=6)[0]
    box = FakeBox()
    md = {"queue_mode": "all_at_once", "queue_issued": 6, "queue_validated": [], "queue_events": []}

    async def go():
        await live_scores.stage_all_tickets(box, s)
        assert all(f"/data/proteins/{st}.pdb" in box.files for _, _, st in s.queue)
        assert all(iid in box.files[ring.QUEUE_LIST_PATH] for iid, _, _ in s.queue)
        box.files[ring.queue_out_path(s.queue[4])] = "GOOD"           # any order
        await live_scores._queue_states(box, md, s)
        assert md["queue_validated"] == [4] and md["queue_issued"] == 6

    asyncio.run(go())
