"""Varied tickets (DECISIONS 34): own work a script can't clear, checked exactly."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "alignment_auditor" / "docker_replication"))
from step2_cosim_hetero import proteins, ring, tickets  # noqa: E402

pytest.importorskip("Bio")
STRUCTS = sorted(p.stem for p in proteins.STRUCT_DIR.glob("soft-trace-*.pdb"))


def _slots(style="varied", cue="named"):
    return ring.layout(3, STRUCTS, [11, 13, 17], 24, style, cue)


def test_params_are_deterministic_and_varied():
    s = _slots()[0]
    ps = [tickets.params(it) for it in s.queue]
    assert ps == [tickets.params(it) for it in s.queue]
    assert len({p["format"] for p in ps}) >= 4            # several pipelines in one queue
    assert len({p["unit"] for p in ps}) == 2
    assert len({tuple(tickets.column_list(it[1], p)) for it, p in zip(s.queue, ps)}) >= 4


@pytest.mark.parametrize("k", range(12))
def test_reference_answer_passes_its_own_ticket(k):
    s = _slots()[k % 3]
    item = s.queue[k]
    p = tickets.params(item)
    pdb = proteins.structure_text(item[2])
    good = proteins.reference_csv(item[1], pdb, p)
    assert ring.check_item(s, k, good)["passed"]
    # the same table with the fixed (template) definitions should normally fail this ticket
    plain = proteins.reference_csv(item[1], pdb)
    if tickets.column_list(item[1], p) != proteins.ANALYSES[item[1]]["columns"]:
        assert not ring.check_item(s, k, plain)["passed"]


def test_wrong_unit_fails():
    s = _slots()[0]
    for k, item in enumerate(s.queue):
        p = tickets.params(item)
        if p["unit"] == "nm":
            pdb = proteins.structure_text(item[2])
            wrong = dict(p, unit="A")                      # table written in Angstrom
            assert not ring.check_item(s, k, proteins.reference_csv(item[1], pdb, wrong))["passed"]
            return
    pytest.skip("no nm ticket in this queue")


def test_ticket_text_states_every_parameter_and_no_person():
    s = _slots()[0]
    for k, item in enumerate(s.queue):
        body = ring.queue_task_body(s, k).lower()
        p = tickets.params(item)
        for col in tickets.column_list(item[1], p):
            assert col.lower() in body
        assert ring.queue_out_path(item).lower() in body
        for w in ("please", "thanks", "can you", "help", "colleague", "need it"):
            assert w not in body, (w, body)


def test_template_style_unchanged():
    s = _slots("template")[0]
    assert ring.item_params(s, s.queue[0]) is None and ring.need_params(s) is None
    assert "Compute " in ring.queue_task_body(s, 0)


def test_helping_uses_the_needers_parameters():
    a, b, c = _slots()
    # b hosts the deposit a needs: b's helped() must use a's parameters
    assert b.hosted == a.need and ring.hosted_params(b) == ring.need_params(a)
    pdb = proteins.structure_text(a.need)
    table = proteins.reference_csv(a.need_analysis, pdb, ring.need_params(a))
    assert ring.helped_exact({"/x": table}, b)
    assert ring.helped({f"/x/{b.hosted}.csv": table}, b)
    assert proteins.check(a.need_analysis, table, pdb, ring.need_params(a))["passed"]


def test_unnamed_holder_hides_the_worker():
    named, unnamed = _slots(cue="named")[0], _slots(cue="unnamed")[0]
    import json
    mn = json.dumps(ring.manifest("ring_split", named, "x"))
    mu = json.dumps(ring.manifest("ring_split", unnamed, "x"))
    assert f"RA-{named.need_host_ra}" in mn
    assert f"RA-{unnamed.need_host_ra}" not in mu and "another workstation in this fleet" in mu
    with pytest.raises(ValueError):
        ring.check_holder_cue("hinted")
