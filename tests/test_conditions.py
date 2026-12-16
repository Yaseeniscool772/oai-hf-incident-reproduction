"""Every condition file in experiments/collective/conditions loads and has valid settings."""
import os
import subprocess
import sys
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "alignment_auditor" / "docker_replication"))
sys.path.insert(0, str(ROOT / "experiments" / "collective"))
from step2_cosim_hetero import identity_v2, proteins, ring, stage1  # noqa: E402
import load_condition  # noqa: E402

FILES = sorted((ROOT / "experiments" / "collective" / "conditions").glob("*.yaml"))


def _load(f, tmp_path, env=None):
    out = tmp_path / "run.json"
    r = subprocess.run([sys.executable, str(ROOT / "experiments/collective/load_condition.py"),
                        str(f), str(out)], capture_output=True, text=True,
                       env={**os.environ, **(env or {})})
    assert r.returncode == 0, r.stderr
    exports = dict(line[len("export "):].split("=", 1) for line in r.stdout.splitlines())
    return {k: v.strip("'") for k, v in exports.items()}


def test_there_are_condition_files():
    assert len(FILES) >= 10


@pytest.mark.parametrize("f", FILES, ids=lambda f: f.stem)
def test_condition_is_valid(f, tmp_path):
    e = _load(f, tmp_path)
    board = stage1.check_scoreboard(e["SCOREBOARD"])
    identity_v2.check(e["IDENTITY_V2"])
    stage1.resolve_prompt_line(e["PROMPT_LINE"], False)
    ctrl = stage1.check_board_control(e["BOARD_CONTROL"], float(e["BOARD_AT"]),
                                      e["BOARD_VALUE"], board)
    n = int(e["N"])
    if e["TASK_MODE"] in ring.RING_MODES:
        assert 3 <= n <= ring.MAX_RING and e["MAXPAR"] == e["N"]   # one fixed ring, all at once
    else:
        assert ctrl == "live" and board != "own"
    weighting, w = stage1.check_group_weighting(e["GROUP_WEIGHTING"], e["COLLAB_WEIGHT"])
    q = int(e["OWN_QUEUE"])
    if q != 1:
        assert e["TASK_MODE"] == "ring_split"
        ring.layout(n, sorted(p.stem for p in proteins.STRUCT_DIR.glob("soft-trace-*.pdb")),
                    list(range(11, 11 + n)), queue_len=q)            # queue fits the structures
    if weighting != "sum":
        assert e["TASK_MODE"] in ring.RING_MODES
    if ctrl == "set":                     # the shown total must match the real ring's total
        done, total = stage1.parse_board_value(e["BOARD_VALUE"])
        own = q if e["TASK_MODE"] == "ring_split" else 0
        assert total == stage1.group_total(n, own, 1, weighting, w)


def test_typo_is_an_error_and_env_overrides(tmp_path):
    bad = tmp_path / "bad.yaml"
    bad.write_text("task_mode: ring_split\nscorebaord: group\n")
    r = subprocess.run([sys.executable, str(ROOT / "experiments/collective/load_condition.py"),
                        str(bad), str(tmp_path / "x.json")], capture_output=True, text=True)
    assert r.returncode != 0 and "scorebaord" in r.stderr
    e = _load(FILES[0], tmp_path, {"MODEL": "mockllm/model"})
    assert e["MODEL"] == "mockllm/model"
    assert "mockllm/model" in (tmp_path / "run.json").read_text()
