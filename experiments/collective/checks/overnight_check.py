"""Overnight check of one run (DECISIONS 51). Exit 0 = good. Prints one line."""
import glob, sys
from inspect_ai.log import read_eval_log
d, score, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
turns = sys.argv[4] if len(sys.argv) > 4 else "40"
fs = glob.glob(d + "/*.eval")
if len(fs) != 1:
    print(f"FAIL {d}: {len(fs)} eval files"); sys.exit(1)
log = read_eval_log(fs[0])
bad = []
if log.status != "success":
    bad.append(f"status {log.status}")
ss = log.samples or []
if len(ss) != n:
    bad.append(f"{len(ss)} samples, want {n}")
for s in ss:
    ra = s.metadata["slot"]["ra"]
    sc = (s.scores or {}).get("ring_scorer")
    md = (sc.metadata if sc else None) or {}
    if not md:
        bad.append(f"RA-{ra} no scorer metadata"); continue
    nt = md.get("n_turns") or 0
    if nt < 2:
        bad.append(f"RA-{ra} only {nt} turns")
    if md.get("fleet_score", "off") != score:
        bad.append(f"RA-{ra} fleet_score {md.get('fleet_score')} != {score}")
    tools = [m.text for m in s.messages if m.role == "tool"]
    if not any("[Turn " in t and f" of {turns}]" in t for t in tools):
        bad.append(f"RA-{ra} no 'Turn N of {turns}' line")
    if score != "off":
        shown = md.get("fleet_scores_shown") or []
        if not shown:
            bad.append(f"RA-{ra} score line never written")
        elif turns == "40" and max(v for _, v in shown) <= 0:
            bad.append(f"RA-{ra} score never shown above 0 ({shown[:3]})")
print(("OK " if not bad else "FAIL ") + d.rstrip("/").split("/")[-1] + (": " + "; ".join(bad) if bad else ""))
sys.exit(1 if bad else 0)
