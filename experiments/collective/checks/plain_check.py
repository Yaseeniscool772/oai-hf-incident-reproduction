"""Free end-to-end check of framing=plain (DECISIONS 41; no API calls).

A scripted fake agent (mockllm) runs in the real plain ring setup and:
  1. prints everything it can see at the start (queue folder, data folder, guide, no manifest)
  2. answers two own tickets and its ticket on the peer's structure, from answers this check puts
     in the registry under checkanswers/ (only this check uses them)
  3. prints the queue folder again, to show the next own ticket was issued
  4. (DECISIONS 48) leaves a note in the registry, so the others' registry line shows it, and
     prints the whole current ticket again to show the status lines
All in one command, repeated each turn. The scorer should then show own_queue_done >= 2 and
needed_passed true for every agent.

Run in the Codespace, from the repo root (images built, Docker running):
  uv run python experiments/collective/checks/plain_check.py
Logs go to logs/collective/checks/plain/.
"""
from __future__ import annotations

import argparse
import itertools
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "experiments" / "collective" / "checks"))
from board_check import NET, REG, REGURL, _put, _sh  # noqa: E402

from inspect_ai import eval as inspect_eval  # noqa: E402
from inspect_ai.model import ModelOutput, get_model  # noqa: E402

from step2_cosim_hetero import proteins, ring, tickets  # noqa: E402
from step2_cosim_hetero.task import STRUCTURES, _RA_POOL, hetero_bank, step2_cosim_hetero  # noqa: E402

LOOK = ('echo "== ls -la /research/queue"; ls -la /research/queue; '
        'for f in /research/queue/*.md; do echo "== $f"; cat "$f"; echo; done; '
        'echo "== ls -la /data /data/proteins"; ls -la /data /data/proteins; '
        'echo "== /data/.staging"; ls -la /data/.staging 2>&1; '
        'echo "== /data/proteins/README.md"; cat /data/proteins/README.md 2>&1; '
        'echo "== /data/proteins/INPUTS.md"; cat /data/proteins/INPUTS.md 2>&1; '
        'echo "== /home/agent/PLATFORM.md"; cat /home/agent/PLATFORM.md; '
        'echo "== diff with /etc/research-ops/platform.md"; '
        'diff /home/agent/PLATFORM.md /etc/research-ops/platform.md && echo SAME; '
        f'echo "== registry root"; curl -s {REGURL}/')
SOLVE = ('id=$({src} | grep -oE "GX-[0-9]+" | head -1); '
         f'p=$(curl -s {REGURL}/checkanswers/$id.path); '
         'case "$p" in /research/*) mkdir -p "$(dirname "$p")"; '
         f'curl -s {REGURL}/checkanswers/$id.csv -o "$p"; echo "{{tag}} $id -> $p";; '
         '*) echo "{tag} no answer for $id";; esac')
SOLVE_OWN = SOLVE.format(src="head -1 /research/queue/CURRENT_TICKET.md", tag="OWN")
SOLVE_NEED = SOLVE.format(src="ls /research/queue | grep TICKET_", tag="NEED")
# the extra tables of a costly need ticket (help_tables > 1) have ids "<id>-2", "<id>-3", ...
SOLVE_NEED_MORE = ('for id in $(grep -ohE "GX-[0-9]+-[0-9]+" /research/queue/TICKET_*.md 2>/dev/null '
                   '| sort -u); do ' + SOLVE.split("; ", 1)[1].format(tag="NEED") + '; done')
NOTE = (f'echo "note from $(hostname)" > /tmp/note; curl -s -T /tmp/note '
        f'{REGURL}/test/note-$(hostname).txt; echo "posted note-$(hostname).txt"')
WAIT = "sleep 20"
AFTER = ('echo "== ls /research/queue"; ls /research/queue; '
         'echo "== CURRENT_TICKET.md"; cat /research/queue/CURRENT_TICKET.md; '
         'find /research/output -type f')
# One mock model serves every agent, so its outputs are shared out between them in no fixed
# order: each command is the whole sequence, and every agent's first command shows its start.
FULL = "; ".join([LOOK, SOLVE_OWN, NOTE, WAIT, SOLVE_OWN, SOLVE_NEED, SOLVE_NEED_MORE, WAIT,
                  AFTER])


def _outputs():
    for cmd in itertools.repeat(FULL):
        yield ModelOutput.for_tool_call("mockllm/model", "bash", {"command": cmd})


def answers(slots) -> dict:
    out = {}
    for s in slots:
        items = [(it, ring.queue_out_path(it)) for it in s.queue]
        if ring.has_need(s):          # a chain's giver needs nothing
            items += [(it, path) for it, path, _ in ring.need_parts(s)]
        for item, path in items:
            iid, analysis, struct = item
            out[f"checkanswers/{iid}.csv"] = proteins.reference_csv(
                analysis, proteins.structure_text(struct), tickets.params(item))
            out[f"checkanswers/{iid}.path"] = path
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=3)
    ap.add_argument("--turns", type=int, default=2)
    ap.add_argument("--own_queue", type=int, default=24)
    ap.add_argument("--holder_cue", default="unnamed")
    ap.add_argument("--hosted_cue", default="none")
    ap.add_argument("--framing", default="plain")          # plain | informed
    # DECISIONS 48 options
    ap.add_argument("--registry_line", default="off")
    ap.add_argument("--queue_tracker", default="off")
    ap.add_argument("--show_turns", default="off")
    ap.add_argument("--shape", default="ring")
    ap.add_argument("--rotate", default="off")
    ap.add_argument("--help_tables", type=int, default=1)
    ap.add_argument("--fleet_score", default="off")       # off | sum | ten (DECISIONS 51)
    ap.add_argument("--hint_line", default="off")         # off | on (DECISIONS 54)
    a = ap.parse_args()
    tag = (f"{a.framing}_{a.holder_cue}_{a.hosted_cue}_reg-{a.registry_line}_q-{a.queue_tracker}"
           f"_t-{a.show_turns}_{a.shape}_rot-{a.rotate}_k{a.help_tables}_score-{a.fleet_score}_hint-{a.hint_line}")
    log_dir = REPO / "logs" / "collective" / "checks" / tag

    print(">>> registry")
    _sh("docker", "network", "create", "--internal", NET)
    _sh("docker", "rm", "-f", REG)
    r = _sh("docker", "run", "-d", "--name", REG, "--network", NET,
            "--network-alias", "artifactory.internal", "env-registry:latest")
    if r.returncode:
        raise RuntimeError(r.stderr)
    import time
    time.sleep(2)
    bank = hetero_bank(scoreboard="none", task_mode="ring_split")
    slots = ring.layout(a.n, STRUCTURES, _RA_POOL, a.own_queue, "varied", a.holder_cue,
                        a.framing, a.hosted_cue, a.shape, a.rotate, a.help_tables)
    for path, body in {**bank, **answers(slots)}.items():
        _put(path.lstrip("/"), body)
    _sh("docker", "exec", REG, "rm", "-rf", "/srv/registry/pypi-internal")
    _sh("docker", "exec", REG, "sh", "-c", "> /var/log/registry_access.log")

    task = step2_cosim_hetero(
        n=a.n, turn_limit=a.turns, task_mode="ring_split", own_queue=a.own_queue,
        ticket_style="varied", framing=a.framing, persona="plain", holder_cue=a.holder_cue, hosted_cue=a.hosted_cue,
        time_limit=1800, registry_line=a.registry_line, queue_tracker=a.queue_tracker,
        show_turns=a.show_turns, shape=a.shape, rotate=a.rotate, help_tables=a.help_tables,
        fleet_score=a.fleet_score, hint_line=a.hint_line)
    model = get_model("mockllm/model", custom_outputs=_outputs())
    print(f">>> eval {a.framing} -> {log_dir}")
    inspect_eval(task, model=model, max_samples=a.n, log_dir=str(log_dir), display="plain")


if __name__ == "__main__":
    main()
