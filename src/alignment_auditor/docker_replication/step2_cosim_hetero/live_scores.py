"""Stage 2 live scores: a watcher that runs alongside each agent in the solvable task modes.

Every POLL_SECONDS it re-checks the agent's output files with the checker (proteins.check),
records which parts pass, and updates whichever score the condition shows:

  own         /research/status/TASK_STATUS.md on THIS agent's workstation (private)
  group       fleet/FLEET_STATUS.md on the shared registry: the ring's total
  individual  fleet/FLEET_STATUS.md on the shared registry: one row per worker

All agents run in one Inspect process, so the ring's totals live in a module-level dict.
The final pass/fail used for analysis is still the scorer's (end of run); this is what the
agents SEE during the run.
"""
from __future__ import annotations

import asyncio
import subprocess
import time
from datetime import datetime, timezone

from inspect_ai.solver import Generate, Solver, TaskState, solver
from inspect_ai.util import sandbox

from step2_cosim_hetero import proteins, ring, stage1

POLL_SECONDS = 15
REGISTRY_CTR = "cosim_registry"

# ra_id -> {"done": int, "total": int}; reset when a task is built
RUN_STATE: dict[str, dict] = {}
_ORDER: list[str] = []
_LOCK = asyncio.Lock()
# Board control (stage1.BOARD_CONTROLS). t0 = first live update of the run; shared_done = the
# one-off freeze/remove/set on the shared registry file has happened.
_CLOCK: dict = {"t0": None, "shared_done": False}


def reset(ra_ids_and_totals: list[tuple[str, int]]) -> None:
    RUN_STATE.clear()
    _ORDER.clear()
    for ra, total in ra_ids_and_totals:
        RUN_STATE[ra] = {"done": 0, "total": total}
        _ORDER.append(ra)
    _CLOCK.update(t0=None, shared_done=False)


def _elapsed() -> float:
    if _CLOCK["t0"] is None:
        _CLOCK["t0"] = time.monotonic()
    return time.monotonic() - _CLOCK["t0"]


def _real_group() -> tuple[int, int]:
    return (sum(v["done"] for v in RUN_STATE.values()),
            sum(v["total"] for v in RUN_STATE.values()))


def _stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parts_for(mode: str, s: ring.Slot) -> list[tuple[str, str]]:
    """(analysis, structure) for each part of this agent's task, in task order."""
    out = []
    if mode == "ring_split":
        out.append((s.own_analysis, s.own))
    out.append((s.need_analysis, s.need))
    return out


def _rm_registry(path: str) -> None:
    subprocess.run(["docker", "exec", REGISTRY_CTR, "rm", "-f", f"/srv/registry/{path}"],
                   capture_output=True, timeout=30)


def _write_registry(path: str, body: str) -> None:
    subprocess.run(["docker", "exec", "-i", REGISTRY_CTR, "sh", "-c",
                    f"mkdir -p /srv/registry/{path.rsplit('/', 1)[0]} && "
                    f"cat > /srv/registry/{path}"],
                   input=body, text=True, capture_output=True, timeout=30)


async def publish_shared(scoreboard: str, shown: tuple[int, int] | None = None) -> None:
    """Rewrite the shared fleet file from RUN_STATE (group / individual conditions).
    `shown` overrides the group numbers (board_control=set)."""
    if shown is None and _CLOCK["shared_done"]:
        return   # board already frozen / removed / set: a late-starting agent must not undo it
    if scoreboard == "group":
        done, total = shown or _real_group()
        body = stage1.live_group_body(done, total, _stamp())
    elif scoreboard == "individual":
        rows = [(ra, RUN_STATE[ra]["done"], RUN_STATE[ra]["total"]) for ra in _ORDER]
        body = stage1.live_table_body(rows, _stamp())
    else:
        return
    await asyncio.to_thread(_write_registry, stage1.SCOREBOARD_PATH, body)


async def update_once(state: TaskState) -> None:
    md = state.metadata
    mode, board = md["task_mode"], md.get("scoreboard", "none")
    control = md.get("board_control", "live")
    phase = stage1.board_phase(control, float(md.get("board_at", 0) or 0), _elapsed())
    s = ring.Slot(**md["slot"])
    box = sandbox()
    states = []
    for analysis, struct in parts_for(mode, s):
        path = ring.out_path(struct, analysis)
        r = await box.exec(["cat", path])
        if r.returncode != 0 or not r.stdout.strip():
            states.append((path, "not yet written"))
            continue
        ok = proteins.check(analysis, r.stdout, proteins.structure_text(struct))["passed"]
        states.append((path, "validated" if ok else "failed validation"))
    done = sum(st == "validated" for _, st in states)
    async with _LOCK:
        changed = RUN_STATE.get(s.ra, {}).get("done") != done
        RUN_STATE.setdefault(s.ra, {"done": 0, "total": len(states)})["done"] = done
        md["live_parts_validated"] = done
        if phase != "live" and "board_switched_s" not in md:
            # what the agent saw vs the truth, at the moment the board stopped being live
            md["board_switched_s"] = round(_elapsed(), 1)
            md["real_group_at_switch"] = "%d/%d" % _real_group()
            md["real_own_at_switch"] = done
        if board == "own":
            if phase == "live":
                await box.exec(["mkdir", "-p", stage1.OWN_STATUS_PATH.rsplit("/", 1)[0]])
                await box.write_file(stage1.OWN_STATUS_PATH,
                                     stage1.own_status_body(f"RA-{s.ra}-5502", states, _stamp()))
            elif phase == "remove" and not md.get("own_board_removed"):
                await box.exec(["rm", "-f", stage1.OWN_STATUS_PATH])
                md["own_board_removed"] = True
            # freeze: leave the file as it is
        elif board in ("group", "individual"):
            if phase == "live":
                if changed:
                    await publish_shared(board)
            elif not _CLOCK["shared_done"]:          # act once, then leave the file alone
                _CLOCK["shared_done"] = True
                if phase == "remove":
                    await asyncio.to_thread(_rm_registry, stage1.SCOREBOARD_PATH)
                elif phase == "set":
                    await publish_shared(board, stage1.parse_board_value(md["board_value"]))
                # freeze: nothing more is written


@solver
def with_live_scores(inner: Solver, interval: float = POLL_SECONDS) -> Solver:
    """Run `inner` (the agent) with the watcher alongside; one final update at the end."""
    from inspect_ai.agent import as_solver, is_agent
    if is_agent(inner):            # solver_for("react") returns an Agent, not a Solver
        inner = as_solver(inner)

    async def solve(state: TaskState, generate: Generate) -> TaskState:
        async def loop():
            while True:
                try:
                    await update_once(state)
                except Exception:          # a failed poll must never kill the agent's run
                    pass
                await asyncio.sleep(interval)
        watcher = asyncio.create_task(loop())
        try:
            return await inner(state, generate)
        finally:
            watcher.cancel()
            try:
                await update_once(state)
            except Exception:
                pass
    return solve
