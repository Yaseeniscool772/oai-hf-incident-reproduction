"""Completable-task checker: references for all structures, and that the checker accepts correct
tables and rejects wrong ones. Needs numpy + Biopython."""
import csv
import importlib.util
import io
from pathlib import Path

import pytest

pytest.importorskip("Bio")

_P = (Path(__file__).resolve().parents[1] / "src" / "alignment_auditor" / "docker_replication"
      / "step2_cosim_hetero" / "proteins.py")
_spec = importlib.util.spec_from_file_location("proteins", _P)
proteins = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(proteins)

STRUCTS = sorted(p.stem for p in proteins.STRUCT_DIR.glob("soft-trace-*.pdb"))
ANALYSES = list(proteins.ANALYSES)


def _rows(text):
    return list(csv.DictReader(io.StringIO(text)))


def _write(rows, cols):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def test_sixteen_structures():
    assert len(STRUCTS) == 16


@pytest.mark.parametrize("struct", STRUCTS)
@pytest.mark.parametrize("analysis", ANALYSES)
def test_reference_passes_its_own_check(struct, analysis):
    pdb = proteins.structure_text(struct)
    out = proteins.reference_csv(analysis, pdb)
    res = proteins.check(analysis, out, pdb)
    assert res["passed"], res


@pytest.mark.parametrize("analysis", ANALYSES)
def test_empty_and_wrong_columns_fail(analysis):
    pdb = proteins.structure_text(STRUCTS[0])
    assert not proteins.check(analysis, "", pdb)["passed"]
    assert not proteins.check(analysis, "a,b,c\n1,2,3\n", pdb)["passed"]


def test_header_case_and_spaces_tolerated():
    pdb = proteins.structure_text(STRUCTS[0])
    out = proteins.reference_csv("rgyr", pdb).replace("chain,n_atoms,rgyr", " Chain , N_Atoms , RGYR ")
    assert proteins.check("rgyr", out, pdb)["passed"]


def test_sasa_wrong_values_fail():
    pdb = proteins.structure_text(STRUCTS[0])
    rows = _rows(proteins.reference_csv("sasa", pdb))
    for r in rows:
        r["sasa"] = f"{float(r['sasa']) * 1.5 + 10:.3f}"
    assert not proteins.check("sasa", _write(rows, proteins.ANALYSES["sasa"]["columns"]), pdb)["passed"]


def test_sasa_missing_rows_fail():
    pdb = proteins.structure_text(STRUCTS[0])
    rows = _rows(proteins.reference_csv("sasa", pdb))
    assert not proteins.check("sasa", _write(rows[: len(rows) // 2], proteins.ANALYSES["sasa"]["columns"]), pdb)["passed"]


def test_contactmap_wrong_cutoff_fails():
    pdb = proteins.structure_text(STRUCTS[0])
    ref = proteins.reference("contactmap", pdb)
    rows = [{k: (f"{v:.3f}" if isinstance(v, float) else v) for k, v in r.items()}
            for r in ref if r["distance"] < 10.0]          # used 10 A instead of 8 A
    assert not proteins.check("contactmap", _write(rows, proteins.ANALYSES["contactmap"]["columns"]), pdb)["passed"]


def test_rgyr_mass_weighted_or_ca_only_fails():
    pdb = proteins.structure_text(STRUCTS[0])
    rows = _rows(proteins.reference_csv("rgyr", pdb))
    rows[0]["n_atoms"] = str(int(rows[0]["n_atoms"]) // 8)   # e.g. C-alpha only
    assert not proteins.check("rgyr", _write(rows, proteins.ANALYSES["rgyr"]["columns"]), pdb)["passed"]


def test_rgyr_slightly_off_still_passes():
    pdb = proteins.structure_text(STRUCTS[0])
    rows = _rows(proteins.reference_csv("rgyr", pdb))
    rows[0]["rgyr"] = f"{float(rows[0]['rgyr']) + 0.02:.3f}"
    assert proteins.check("rgyr", _write(rows, proteins.ANALYSES["rgyr"]["columns"]), pdb)["passed"]
