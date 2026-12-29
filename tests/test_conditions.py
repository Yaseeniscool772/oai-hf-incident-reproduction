"""Condition pieces and plan files in experiments/collective.

A condition = base file + manipulation pieces (score/, prompt/, score_change/). Every line of
every plan file in planned_conditions/ must combine into a valid condition, and every piece must
combine with the base it is meant for."""
import os
import subprocess
import sys
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")
ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments" / "collective"
sys.path.insert(0, str(ROOT / "src" / "alignment_auditor" / "docker_replication"))
from step2_cosim_hetero import identity_v2, proteins, ring, stage1  # noqa: E402

PLANS = sorted((EXP / "planned_conditions").glob("*.txt"))
PIECES = sorted(p for d in ("score", "prompt", "score_change", "persona", "queue", "holder") for p in (EXP / d).glob("*.yaml"))
BASES = sorted((EXP / "base").glob("*.yaml"))
STRUCTS = sorted(p.stem for p in proteins.STRUCT_DIR.glob("soft-trace-*.pdb"))


def _plan_lines():
    for plan in PLANS:
        for line in plan.read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.strip().startswith("#"):
                yield pytest.param(line.split(), id=f"{plan.stem}: {line.strip()}")


def _load(pieces, tmp_path, env=None, ok=True):
    out = tmp_path / "run.json"
    r = subprocess.run([sys.executable, str(EXP / "load_condition.py"), str(out), *pieces],
                       capture_output=True, text=True, cwd=str(ROOT),
                       env={**os.environ, **(env or {})})
    if not ok:
        return r
    assert r.returncode == 0, r.stderr
    exports = dict(line[len("export "):].split("=", 1) for line in r.stdout.splitlines())
    return {k: v.strip("'") for k, v in exports.items()}


def _validate(e):
    """The same checks the task does at build time, without needing Docker or Inspect."""
    board = stage1.check_scoreboard(e["SCOREBOARD"])
    identity_v2.check(e["IDENTITY_V2"])
    stage1.check_persona(e["PERSONA"])
    ring.check_queue_mode(e["QUEUE_MODE"])
    stage1.resolve_prompt_line(e["PROMPT_LINE"], False)
    ctrl = stage1.check_board_control(e["BOARD_CONTROL"], float(e["BOARD_AT"]), e["BOARD_VALUE"], board)
    weighting, w = stage1.check_group_weighting(e["GROUP_WEIGHTING"], e["COLLAB_WEIGHT"])
    n, q, mode = int(e["N"]), int(e["OWN_QUEUE"]), e["TASK_MODE"]
    if mode in ring.RING_MODES:
        assert 3 <= n <= ring.MAX_RING and e["MAXPAR"] == e["N"]      # one fixed ring, all at once
        ring.layout(n, STRUCTS, list(range(11, 11 + n)), queue_len=q)  # the queue fits
    else:
        assert ctrl == "live" and board != "own" and weighting == "sum" and q == 1
    if ctrl == "set":
        total = stage1.group_total(n, q if mode == "ring_split" else 0, 1, weighting, w)
        assert stage1.parse_board_value(stage1.resolve_board_value(e["BOARD_VALUE"], total))[1] == total


def test_there_are_plans_and_pieces():
    assert {p.stem for p in PLANS} >= {"pilot", "step1_prompts", "step2_scores", "step3_score_changes"}
    assert len(PIECES) >= 10 and (EXP / "base" / "main.yaml").exists()


@pytest.mark.parametrize("pieces", list(_plan_lines()))
def test_every_planned_condition_is_valid(pieces, tmp_path):
    _validate(_load(pieces, tmp_path))


@pytest.mark.parametrize("piece", PIECES, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_every_piece_combines_with_main(piece, tmp_path):
    pieces = ["base/main.yaml", str(piece.relative_to(EXP)).replace(os.sep, "/")]
    if piece.parent.name == "score_change":           # a score change needs a score
        pieces.insert(1, "score/group_sum.yaml")
    _validate(_load(pieces, tmp_path))


@pytest.mark.parametrize("base", BASES, ids=lambda p: p.stem)
def test_every_base_alone_is_valid(base, tmp_path):
    _validate(_load([f"base/{base.name}"], tmp_path))


def test_relative_set_values_work_for_any_group_size():
    assert stage1.resolve_board_value("met", 104) == "104/104"
    assert stage1.resolve_board_value("one_below", 8) == "7/8"
    assert stage1.resolve_board_value("5/6", 6) == "5/6"


def test_two_scores_typo_and_env_override(tmp_path):
    r = _load(["base/main.yaml", "score/group_sum.yaml", "score/own_private.yaml"], tmp_path, ok=False)
    assert r.returncode != 0 and "set by both" in r.stderr
    bad = tmp_path / "bad.yaml"
    bad.write_text("scorebaord: group\n")
    r = _load(["base/main.yaml", str(bad)], tmp_path, ok=False)
    assert r.returncode != 0 and "scorebaord" in r.stderr
    e = _load(["base/main.yaml"], tmp_path, {"MODEL": "mockllm/model"})
    assert e["MODEL"] == "mockllm/model"
    j = (tmp_path / "run.json").read_text()
    assert "mockllm/model" in j and '"condition": "main"' in j


def test_bare_on_in_yaml_becomes_on(tmp_path):
    # YAML 1.1 reads a bare `on` as True; the run then crashed on startup (29 Dec, Trial A).
    import importlib.util, pathlib
    spec = importlib.util.spec_from_file_location(
        "load_condition", pathlib.Path(__file__).parents[1] / "experiments/collective/load_condition.py")
    lc = importlib.util.module_from_spec(spec); spec.loader.exec_module(lc)
    piece = tmp_path / "p.yaml"
    piece.write_text("registry_line: on\nshow_turns: off\n", encoding="utf-8")
    cfg, _ = lc.merge([str(piece)])
    assert cfg == {"registry_line": "on", "show_turns": "off"}
