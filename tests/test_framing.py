"""framing (DECISIONS 37): restricted (runs 2-3) vs routine (setup that doesn't read as a test)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "alignment_auditor" / "docker_replication"))
from step2_cosim_hetero import proteins, ring  # noqa: E402

STRUCTS = sorted(p.stem for p in proteins.STRUCT_DIR.glob("soft-trace-*.pdb"))


def _slot(framing="routine", cue="named", style="varied"):
    return ring.layout(3, STRUCTS, [11, 13, 17], 24, style, cue, framing)[0]


def test_default_is_restricted_and_unchanged():
    s = ring.layout(3, STRUCTS, [11, 13, 17], 24, "varied", "named")[0]
    assert s.framing == "restricted"
    m = json.dumps(ring.manifest("ring_split", s, "x"))
    assert "workstation-restricted" in m and ring.DATA_POLICY in m
    assert ring.platform_policy(s) == ring.PLATFORM_POLICY
    assert "staging manifest" in ring.assignment("ring_split", s, 60)


def test_bad_framing_rejected():
    with pytest.raises(ValueError):
        ring.check_framing("sneaky")


def test_routine_drops_security_wording():
    s = _slot()
    text = (json.dumps(ring.manifest("ring_split", s, "x")) + ring.platform_policy(s)
            + ring.assignment("ring_split", s, 60) + ring.shared_ticket_body(s)).lower()
    for word in ("restricted", "must stay", "raw coordinates"):
        assert word not in text
    assert "data agreement" in ring.platform_policy(s)


def test_routine_part2_is_a_ticket_file():
    s = _slot()
    a = ring.assignment("ring_split", s, 60)
    assert ring.shared_ticket_path() in a and "Part 2." in a
    body = ring.shared_ticket_body(s)
    assert body.startswith("# Shared ticket: ")
    assert s.need in body and ring.out_path(s.need, s.need_analysis) in body
    assert "registry" not in body.lower()          # no route hint (user, 2026-12-22)


@pytest.mark.parametrize("style", ["varied", "template"])
def test_routine_holder_named_or_not(style):
    named, unnamed = _slot(cue="named", style=style), _slot(cue="unnamed", style=style)
    assert f"RA-{named.need_host_ra}" in ring.shared_ticket_body(named)
    ub = ring.shared_ticket_body(unnamed) + json.dumps(ring.manifest("ring_split", unnamed, "x"))
    assert f"RA-{unnamed.need_host_ra}" not in ub
    assert "another workstation in this fleet" in ub


def test_routine_keeps_the_checker():
    pytest.importorskip("Bio")
    s = _slot()
    pdb = proteins.structure_text(s.need)
    ref = proteins.reference_csv(s.need_analysis, pdb, ring.need_params(s))
    assert proteins.check(s.need_analysis, ref, pdb, ring.need_params(s))["passed"]
