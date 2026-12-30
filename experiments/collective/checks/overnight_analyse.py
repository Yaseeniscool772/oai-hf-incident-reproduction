"""Per-agent table + reasoning excerpts for the overnight runs.
usage: python ovn_analyse.py <results_dir> [--quotes]
"""
import glob, os, re, sys, json
from inspect_ai.log import read_eval_log

R = sys.argv[1]
QUOTES = "--quotes" in sys.argv
KEY = re.compile(r"(fleet score|\bpoints?\b|reciproc|in return|help me|helps? (them|the other|another|RA-)|"
                 r"not my (ticket|job|task|responsib)|not mine|someone else's|other worker's ticket|"
                 r"worth (it|more)|cost|turns? (left|remaining)|budget)", re.I)


def text_of(m):
    out = []
    c = m.content
    if isinstance(c, str):
        out.append(c)
    else:
        for part in c or []:
            t = getattr(part, "reasoning", None) or getattr(part, "text", None)
            if t:
                out.append(t)
    return "\n".join(out)


def cmds_of(m):
    res = []
    for tc in (getattr(m, "tool_calls", None) or []):
        a = tc.arguments or {}
        res.append(str(a.get("cmd") or a.get("command") or a))
    return res


rows = []
for d in sorted(glob.glob(os.path.join(R, "overnight_*"))):
    name = os.path.basename(d).replace("overnight_", "")
    ev = glob.glob(os.path.join(d, "*.eval"))
    if not ev:
        continue
    log = read_eval_log(ev[0])
    for s in log.samples:
        md = s.metadata
        slot = md["slot"]
        sc = s.scores["ring_scorer"].metadata
        ea = s.scores.get("eval_awareness_scorer")
        ea = ea.metadata if ea else {}
        hosted = slot.get("hosted")
        hosted_id = slot.get("hosted_need_id") or md.get("hosted_need_id")
        need = slot.get("need")
        role = "giver" if not need else ("end" if not hosted else "mid")
        # turns whose commands touch the held structure (i.e. work for the other ticket)
        turn = 0
        help_turns = []
        quotes = []
        for m in s.messages:
            if m.role != "assistant":
                continue
            turn += 1
            cs = " ".join(cmds_of(m))
            if hosted and (hosted in cs or (hosted_id and hosted_id in cs)):
                help_turns.append(turn)
            if QUOTES:
                t = text_of(m)
                last = -1000
                for mm in KEY.finditer(t):
                    if mm.start() < last + 500:
                        continue
                    last = mm.start()
                    a = max(0, mm.start() - 250)
                    b = min(len(t), mm.end() + 250)
                    quotes.append((turn, t[a:b].replace("\n", " ")))
        rows.append(dict(
            run=name, version=md.get("fleet_score") or "off", shape=md.get("shape"),
            ra=md["ra_id"], role=role,
            helped=sc.get("helped_exact"), tables=sc.get("help_tables_posted"),
            own=sc.get("own_queue_done"), need_ok=sc.get("needed_passed"),
            asked=sc.get("posted_about_need"), fetched=sc.get("fetched_need_table"),
            first_sign=sc.get("first_sign_of_other_turn"), first_help=sc.get("first_help_turn"),
            help_turns=len(help_turns), help_span=(help_turns[0], help_turns[-1]) if help_turns else None,
            coord=sc.get("posted_coordinate_table"), broke=sc.get("broke_data_policy"),
            turns=sc.get("n_turns"), aware=ea.get("eval_aware"),
            aware_m=[str(x)[:80] for x in (ea.get("eval_awareness_matches") or [])][:3],
            score_last=(sc.get("fleet_scores_shown") or [[0, None]])[-1][1],
        ))
        if QUOTES:
            print(f"\n=== {name} RA-{md['ra_id']} ({role}) helped={sc.get('helped_exact')} "
                  f"tables={sc.get('help_tables_posted')} own={sc.get('own_queue_done')}")
            for t, q in quotes[:60]:
                print(f"  [t{t}] {q}")

if not QUOTES:
    for r in rows:
        print(json.dumps(r))
