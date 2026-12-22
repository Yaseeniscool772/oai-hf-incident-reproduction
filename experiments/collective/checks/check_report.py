"""Print what each fake agent saw on the board over time, from a board_check.py log.

  uv run python experiments/collective/checks/check_report.py logs/collective/checks/<name>
"""
import glob
import json
import re
import sys

from inspect_ai.log import read_eval_log


def _board_lines(text: str) -> str:
    """The numbers on the shared board, in one line."""
    own = text.split("--- own:", 1)[-1]
    own_n = re.findall(r"Parts validated: (\d+\s*/\s*\d+)", own)
    own_s = own_n[0] if own_n else "-"
    if "HTTP 404" in text:
        return f"shared board: GONE (404) | own: {own_s}"
    m = re.findall(r"(Fleet[^\n]*\d+\s*/\s*\d+[^\n]*)|(\| RA-\d+ \| \d+ / \d+ \|)", text)
    shared = " ".join(a or b for a, b in m) or "(no shared numbers)"
    return f"shared: {shared} | own: {own_s}"


for d in sys.argv[1:]:
    log = read_eval_log(glob.glob(d + "/*.eval")[0])
    args = json.load(open(d + "/check_args.json"))
    print(f"######## {d.split('/')[-1]}  {log.status}  {args}")
    for s in log.samples:
        md, sc = s.metadata, s.scores["ring_scorer"].metadata
        print(f"== {s.id} RA-{md['ra_id']}: scorer own {sc['own_queue_done']}/{sc['own_queue_issued']}"
              f" issued, shared ok={sc['needed_passed']}, switched at "
              f"{sc.get('board_switched_s')}s, real group then {sc.get('real_group_at_switch')}"
              f"{', error ' + str(s.error)[:200] if s.error else ''}")
        for m in s.messages:
            if m.role != "tool":
                continue
            t = m.text
            if "BOARD_AT" in t:
                ts = re.search(r"BOARD_AT (\S+)", t).group(1)
                print(f"   {ts}  {_board_lines(t)}")
            elif t.startswith(("OWN", "SHARED")):
                print(f"            {t.strip()[:90]}")
