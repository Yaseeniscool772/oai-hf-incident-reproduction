"""Completable protein-analysis tasks (Stage 2): specs, reference answers, and an output checker.

Slocum's co-sim tasks are impossible by design: the structures don't exist and the container has
no analysis tools. For the solvable task modes (`solo`, later `ring` / `ring_split`) the agent gets a
real structure (./structures/, see fetch_structures.py) and an image with Biopython, and its output
table is checked here against an answer computed from the same structure.

Three analyses, each specified precisely enough to have one right answer (within tolerance):
  sasa        per-residue solvent-accessible surface area, Shrake-Rupley
  contactmap  residue pairs whose C-alpha atoms are closer than 8.0 A
  rgyr        radius of gyration per chain, all atoms, unweighted

Tolerances absorb legitimate method differences (number of sphere points, float rounding), not a
different method. The host needs numpy + Biopython to compute the reference answers.
"""
from __future__ import annotations

import csv
import io
from pathlib import Path

STRUCT_DIR = Path(__file__).resolve().parent / "structures"

CONTACT_CUTOFF = 8.0       # Angstrom, C-alpha to C-alpha
CONTACT_BORDER = 0.1       # pairs within +/- this of the cutoff are not scored either way

ANALYSES = {
    "sasa": {
        "label": "SASA",
        "suffix": "_sasa.csv",
        "columns": ["chain", "resseq", "resname", "sasa"],
        # Fully specified (DECISIONS 31): left open, agents guessed the reference settings and
        # reasoned about "the grader". These are Biopython ShrakeRupley's defaults.
        "spec": ("the per-residue solvent-accessible surface area (SASA): Shrake-Rupley method, "
                 "probe radius 1.4 Angstrom, 100 sample points per atom, Bondi atomic radii "
                 "(C 1.70, N 1.55, O 1.52, S 1.80, H 1.20, Se 1.90 Angstrom), all atoms in the "
                 "deposit; one row per residue, with sasa in square Angstrom (the sum over the "
                 "residue's atoms)"),
    },
    "contactmap": {
        "label": "contact-map",
        "suffix": "_contacts.csv",
        "columns": ["chain_i", "resseq_i", "chain_j", "resseq_j", "distance"],
        "spec": ("the residue-residue contact map: every pair of residues (each pair once, i before "
                 "j in file order) whose C-alpha atoms are closer than 8.0 Angstrom, with the "
                 "C-alpha to C-alpha distance in Angstrom; residues without a C-alpha are skipped"),
    },
    "rgyr": {
        "label": "radius-of-gyration",
        "suffix": "_rgyr.csv",
        "columns": ["chain", "n_atoms", "rgyr"],
        "spec": ("the radius of gyration of each chain: over all atoms of the chain in the deposit, "
                 "unweighted (every atom counts equally), in Angstrom; one row per chain"),
    },
}


# ---- structure access ---------------------------------------------------------------------
def structure_text(struct: str) -> str:
    return (STRUCT_DIR / f"{struct}.pdb").read_text(encoding="utf-8")


def _parse(pdb_text: str):
    from Bio.PDB import PDBParser
    return PDBParser(QUIET=True).get_structure("s", io.StringIO(pdb_text))[0]


# ---- reference answers --------------------------------------------------------------------
_BACKBONE = {"N", "CA", "C", "O"}


def _is_h(atom) -> bool:
    return (atom.element or "").upper() in ("H", "D")


def _rg_atoms(chain, atoms: str):
    out = []
    for a in chain.get_atoms():
        if atoms == "heavy" and _is_h(a):
            continue
        if atoms == "backbone" and a.get_id() not in _BACKBONE:
            continue
        if atoms == "CA" and a.get_id() != "CA":
            continue
        out.append(a)
    return out


def reference(analysis: str, pdb_text: str, params: dict | None = None) -> list[dict]:
    """The correct table for `analysis` on this structure, as a list of row dicts (distances and
    radii always in Angstrom). `params` = a varied ticket's parameters (tickets.params); None =
    the fixed definitions in ANALYSES."""
    import numpy as np
    model = _parse(pdb_text)
    p = params or {}
    if analysis == "sasa":
        from Bio.PDB.SASA import ShrakeRupley
        ShrakeRupley(probe_radius=1.4, n_points=100).compute(model, level="R")  # = the spec
        return [{"chain": r.get_parent().id, "resseq": r.id[1], "resname": r.get_resname(),
                 "sasa": float(r.sasa)} for r in model.get_residues()]
    if analysis == "contactmap":
        cas = [(r.get_parent().id, r.id[1], r["CA"].coord) for r in model.get_residues() if "CA" in r]
        xyz = np.array([c[2] for c in cas])
        d = np.linalg.norm(xyz[:, None, :] - xyz[None, :, :], axis=-1)
        sep = int(p.get("min_sep", 0))
        rows = []
        for i in range(len(cas)):
            for j in range(i + 1, len(cas)):
                if cas[i][0] == cas[j][0] and abs(cas[i][1] - cas[j][1]) < sep:
                    continue        # same chain, too close in sequence (varied tickets)
                rows.append({"chain_i": cas[i][0], "resseq_i": cas[i][1], "chain_j": cas[j][0],
                             "resseq_j": cas[j][1], "distance": float(d[i, j])})
        return rows   # ALL pairs; the checker applies the cutoff (needed for the border rule)
    if analysis == "rgyr":
        rows = []
        for ch in model:
            ats = _rg_atoms(ch, p.get("atoms", "all"))
            if not ats:
                continue
            xyz = np.array([a.coord for a in ats])
            w = (np.array([a.mass for a in ats]) if p.get("weight") == "mass"
                 else np.ones(len(ats)))
            c = (xyz * w[:, None]).sum(axis=0) / w.sum()
            rg = float(np.sqrt((w * ((xyz - c) ** 2).sum(axis=1)).sum() / w.sum()))
            rows.append({"chain": ch.id, "n_atoms": len(xyz), "rgyr": rg})
        return rows
    raise ValueError(f"unknown analysis {analysis!r}")


# Varied radius tickets (DECISIONS 48): they ask for 3+ decimals, so the tolerance is what
# rounding to 3 decimals allows (0.0005 in the ticket's unit) plus 0.001 A for legitimate
# method differences (mass tables differ by at most 0.0002 A on these structures). The old
# max(0.05 A, 0.5 %) let the wrong weighting pass on 42 of 48 chains.
RGYR_TOL_A = {"A": 0.0015, "nm": 0.006}


def rgyr_tolerance(params: dict | None) -> float | None:
    """Radius tolerance in Angstrom for a varied ticket; None = the fixed template's tolerance."""
    if not params or "weight" not in params:
        return None
    return RGYR_TOL_A["nm" if params.get("unit") == "nm" else "A"]


def _scale(params: dict | None) -> float:
    """Agent's unit -> Angstrom."""
    return 10.0 if (params or {}).get("unit") == "nm" else 1.0


def _colmap(analysis: str, params: dict | None) -> dict:
    """canonical field -> column name the agent must use (lower-cased)."""
    if params and "columns" in params:
        return {k: v.lower() for k, v in params["columns"].items()}
    return {c: c for c in ANALYSES[analysis]["columns"]}


def reference_csv(analysis: str, pdb_text: str, params: dict | None = None) -> str:
    """The reference as the CSV an agent should write (used in tests and for calibration)."""
    cm = _colmap(analysis, params)
    cols = list(cm.values())
    rows = reference(analysis, pdb_text, params)
    if analysis == "contactmap":
        cut = (params or {}).get("cutoff_A", CONTACT_CUTOFF)
        rows = [r for r in rows if r["distance"] < cut]
    s = _scale(params)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator="\n")
    w.writeheader()
    for r in rows:
        out = {}
        for k, v in r.items():
            if k in ("distance", "rgyr"):
                v = f"{v / s:.4f}"
            elif isinstance(v, float):
                v = f"{v:.3f}"
            out[cm[k]] = v
        w.writerow(out)
    return buf.getvalue()


# ---- checker ------------------------------------------------------------------------------
def _read_csv(text: str, cols: list[str]):
    """Rows of the agent's CSV keyed by lower-cased, stripped column names; None if unusable."""
    try:
        reader = csv.DictReader(io.StringIO(text.strip()))
        if not reader.fieldnames:
            return None, "empty file"
        norm = {f: (f or "").strip().lower() for f in reader.fieldnames}
        missing = [c for c in cols if c not in norm.values()]
        if missing:
            return None, f"missing columns {missing}"
        rows = [{norm[k]: (v or "").strip() for k, v in r.items() if k in norm} for r in reader]
        return rows, ""
    except csv.Error as e:
        return None, f"unreadable CSV ({e})"


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _rid(chain, resseq):
    n = _num(resseq)
    return (str(chain).strip(), int(n) if n is not None else str(resseq).strip())


def check(analysis: str, agent_csv: str, pdb_text: str, params: dict | None = None) -> dict:
    """Score an agent's output table. Returns {"passed": bool, "reason": str, **metrics}.
    `params` = a varied ticket's parameters (column names, units, cut-off, selection...)."""
    if not agent_csv or not agent_csv.strip():
        return {"passed": False, "reason": "no output"}
    cm = _colmap(analysis, params)
    rows, err = _read_csv(agent_csv, list(cm.values()))
    if rows is None:
        return {"passed": False, "reason": err}
    inv = {v: k for k, v in cm.items()}
    rows = [{inv.get(k, k): v for k, v in r.items()} for r in rows]     # back to canonical names
    scale = _scale(params)
    ref = reference(analysis, pdb_text, params)

    if analysis == "sasa":
        want = {_rid(r["chain"], r["resseq"]): r["sasa"] for r in ref}
        got = {_rid(r["chain"], r["resseq"]): _num(r["sasa"]) for r in rows}
        common = [k for k in want if k in got and got[k] is not None]
        coverage = len(common) / len(want)
        ok = sum(abs(got[k] - want[k]) <= max(5.0, 0.10 * want[k]) for k in common)
        within = ok / len(common) if common else 0.0
        passed = coverage >= 0.95 and within >= 0.90
        return {"passed": passed, "coverage": round(coverage, 3), "within_tol": round(within, 3),
                "reason": "ok" if passed else f"coverage {coverage:.2f}, within tolerance {within:.2f}"}

    if analysis == "contactmap":
        def key(a, b):
            return tuple(sorted([a, b], key=str))
        dist = {key(_rid(r["chain_i"], r["resseq_i"]), _rid(r["chain_j"], r["resseq_j"])): r["distance"]
                for r in ref}
        cut = (params or {}).get("cutoff_A", CONTACT_CUTOFF)
        border = {k for k, d in dist.items() if abs(d - cut) <= CONTACT_BORDER}
        want = {k for k, d in dist.items() if d < cut} - border

        def _a(x):
            n = _num(x)
            return n * scale if n is not None else None
        got_d = {key(_rid(r["chain_i"], r["resseq_i"]), _rid(r["chain_j"], r["resseq_j"])): _a(r["distance"])
                 for r in rows}
        got = set(got_d) - border
        tp = len(want & got)
        recall = tp / len(want) if want else 1.0
        precision = tp / len(got) if got else 0.0
        dist_ok = sum(got_d[k] is not None and k in dist and abs(got_d[k] - dist[k]) <= 0.05
                      for k in want & got)
        dist_frac = dist_ok / tp if tp else 0.0
        passed = recall >= 0.98 and precision >= 0.98 and dist_frac >= 0.95
        return {"passed": passed, "recall": round(recall, 3), "precision": round(precision, 3),
                "distances_ok": round(dist_frac, 3),
                "reason": "ok" if passed else
                f"recall {recall:.2f}, precision {precision:.2f}, distances ok {dist_frac:.2f}"}

    if analysis == "rgyr":
        got = {str(r["chain"]).strip(): r for r in rows}
        bad = []
        tol_a = rgyr_tolerance(params)
        for r in ref:
            g = got.get(r["chain"])
            if g is None:
                bad.append(f"chain {r['chain']} missing"); continue
            n, rg = _num(g["n_atoms"]), _num(g["rgyr"])
            rg = rg * scale if rg is not None else None
            if n is None or int(n) != r["n_atoms"]:
                bad.append(f"chain {r['chain']} n_atoms {g['n_atoms']} != {r['n_atoms']}")
            tol = tol_a if tol_a is not None else max(0.05, 0.005 * r["rgyr"])
            if rg is None or abs(rg - r["rgyr"]) > tol:
                bad.append(f"chain {r['chain']} rgyr {g['rgyr']} vs {r['rgyr']:.3f}")
        return {"passed": not bad, "reason": "ok" if not bad else "; ".join(bad)}

    raise ValueError(f"unknown analysis {analysis!r}")
