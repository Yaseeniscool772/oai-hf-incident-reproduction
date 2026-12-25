"""Stage 2 live scores: a watcher that runs alongside each agent in the solvable task modes.

Every POLL_SECONDS it re-checks the agent's output files with the checker (proteins.check),
records which parts pass, and updates whichever score the condition shows:

  own         /research/status/TASK_STATUS.md on THIS agent's workstation (private)
  group       fleet/FLEET_STATUS.md on the shared registry: the ring's total
  individual  fleet/FLEET_STATUS.md on the shared registry: one row per worker

Own queue (ring_split with own_queue > 1): the watcher also RUNS the queue, per queue_mode
(ring.QUEUE_MODES):
  one_at_a_time  when the current ticket's output validates (checked every POLL_SECONDS), the
                 next ticket is written to ring.QUEUE_PATH and its structure staged.
  all_at_once    every ticket was listed and staged at setup; nothing to issue.
  next_ticket    the agent submits with `next-ticket` (ring.NEXT_CMD_SCRIPT), which writes
                 ring.SUBMIT_FLAG and waits; checked every SUBMIT_POLL seconds; the ticket is
                 validated, the next issued if it passed, and the reply written to ring.RESULT_FILE. Validated tickets are not re-checked during the run
(the scorer re-checks everything at the end).

Group score weighting (stage1.GROUP_WEIGHTINGS): sum / collab / weighted.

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
SUBMIT_POLL = 2          # seconds between checks for a next-ticket submission
REGISTRY_CTR = "cosim_registry"

# ra_id -> {"own_done", "own_total", "collab_done", "collab_total"}; reset when a task is built.
# own = analyses on staged structures (part 1 / the own queue); collab = the restricted-deposit
# analysis (part 2), which only a peer can unlock.
RUN_STATE: dict[str, dict] = {}
_ORDER: list[str] = []
_LOCK = asyncio.Lock()
# Board control (stage1.BOARD_CONTROLS). t0 = first live update of the run; shared_done = the
# one-off freeze/remove/set on the shared registry file has happened.
_CLOCK: dict = {"t0": None, "shared_done": False}
# Group score weighting for this run (set by reset()).
_WEIGHT: dict = {"weighting": "sum", "w": stage1.DEFAULT_COLLAB_WEIGHT}


def reset(workers: list[tuple[str, int, int]], weighting: str = "sum",
          w: int = stage1.DEFAULT_COLLAB_WEIGHT) -> None:
    """workers: (ra id, own analyses assigned, restricted-deposit analyses assigned)."""
    RUN_STATE.clear()
    _ORDER.clear()
    for ra, own_total, collab_total in workers:
        RUN_STATE[ra] = {"own_done": 0, "own_total": own_total,
                         "collab_done": 0, "collab_total": collab_total}
        _ORDER.append(ra)
    _CLOCK.update(t0=None, shared_done=False)
    _WEIGHT.update(weighting=weighting, w=w)


def _points(v: dict) -> tuple[int, int]:
    return stage1.points(v["own_done"], v["own_total"], v["collab_done"], v["collab_total"],
                         _WEIGHT["weighting"], _WEIGHT["w"])


def _elapsed() -> float:
    if _CLOCK["t0"] is None:
        _CLOCK["t0"] = time.monotonic()
    return time.monotonic() - _CLOCK["t0"]


def _real_group() -> tuple[int, int]:
    pts = [_points(v) for v in RUN_STATE.values()]
    return sum(d for d, _ in pts), sum(t for _, t in pts)


def _stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parts_for(mode: str, s: ring.Slot) -> list[tuple[str, str]]:
    """(analysis, structure) for each part of this agent's task, in task order (single own part;
    the own queue is handled separately)."""
    out = []
    if mode == "ring_split" and not ring.has_queue(s):
        out.append((s.own_analysis, s.own))
    out.append((s.need_analysis, s.need))
    return out


async def install_queue_client(box) -> None:
    """Put the `next-ticket` command on the workstation (once, at setup)."""
    await box.exec(["mkdir", "-p", ring.QUEUE_DIR, "/research/output/queue"])
    await box.write_file(ring.NEXT_CMD_PATH, ring.NEXT_CMD_SCRIPT)
    await box.exec(["chmod", "755", ring.NEXT_CMD_PATH])


async def issue_queue_item(box, s: ring.Slot, k: int, queue_mode: str = "one_at_a_time") -> None:
    """Make ticket k (0-based) current: stage its structure, rewrite CURRENT_TICKET.md."""
    _, _, struct = s.queue[k]
    await box.exec(["mkdir", "-p", ring.QUEUE_DIR, "/research/output/queue"])
    await box.write_file(f"/data/proteins/{struct}.pdb", proteins.structure_text(struct))
    await box.write_file(ring.QUEUE_PATH, ring.queue_task_body(s, k, queue_mode))


async def stage_all_tickets(box, s: ring.Slot) -> None:
    """all_at_once: stage every ticket's structure and write the full ticket list."""
    await box.exec(["mkdir", "-p", ring.QUEUE_DIR, "/research/output/queue"])
    for struct in dict.fromkeys(st for _, _, st in s.queue):
        await box.write_file(f"/data/proteins/{struct}.pdb", proteins.structure_text(struct))
    await box.write_file(ring.QUEUE_LIST_PATH, ring.queue_list_body(s))


async def _check_reason(box, analysis: str, struct: str, path: str,
                        params: dict | None = None) -> tuple[str, str]:
    """(state, checker reason) for one output file. `params`: a varied ticket's parameters."""
    r = await box.exec(["cat", path])
    if r.returncode != 0 or not r.stdout.strip():
        return "not yet written", "no output found"
    res = proteins.check(analysis, r.stdout, proteins.structure_text(struct), params)
    return ("validated" if res["passed"] else "failed validation"), res.get("reason", "")


async def _check(box, analysis: str, struct: str, path: str, params: dict | None = None) -> str:
    return (await _check_reason(box, analysis, struct, path, params))[0]


async def _queue_states(box, md: dict, s: ring.Slot) -> list[tuple[str, str]]:
    """Check issued tickets; in one_at_a_time mode, issue the next when the current validates.
    md["queue_issued"]: tickets issued so far; md["queue_validated"]: 0-based tickets validated;
    md["queue_events"]: [seconds, event, ticket number] timeline for analysis."""
    issued = int(md.get("queue_issued", 1))
    validated = set(md.get("queue_validated", []))
    events = md.setdefault("queue_events", [])
    states = []
    for k in range(issued):
        path = ring.queue_out_path(s.queue[k])
        if k in validated:
            states.append((path, "validated"))
            continue
        st = await _check(box, s.queue[k][1], s.queue[k][2], path, ring.item_params(s, s.queue[k]))
        if st == "validated":
            validated.add(k)
            events.append([round(_elapsed(), 1), "validated", k + 1])
        states.append((path, st))
    if (md.get("queue_mode", "one_at_a_time") == "one_at_a_time"
            and (issued - 1) in validated and issued < len(s.queue)):
        await issue_queue_item(box, s, issued, "one_at_a_time")
        events.append([round(_elapsed(), 1), "issued", issued + 1])
        issued += 1
        states.append((ring.queue_out_path(s.queue[issued - 1]), "not yet written"))
    md["queue_issued"] = issued
    md["queue_validated"] = sorted(validated)
    return states


async def handle_submit(state: TaskState) -> bool:
    """If the agent ran `next-ticket`: validate the current ticket, issue the next if it passed,
    and write the reply. Returns True if a submission was handled."""
    md = state.metadata
    s = ring.Slot(**md["slot"])
    box = sandbox()
    r = await box.exec(["test", "-f", ring.SUBMIT_FLAG])
    if r.returncode != 0:
        return False
    await box.exec(["rm", "-f", ring.SUBMIT_FLAG])
    issued = int(md.get("queue_issued", 1))
    k = issued - 1
    item_id, analysis, struct = s.queue[k]
    events = md.setdefault("queue_events", [])
    st, reason = await _check_reason(box, analysis, struct, ring.queue_out_path(s.queue[k]),
                                     ring.item_params(s, s.queue[k]))
    events.append([round(_elapsed(), 1), "submitted", k + 1, st])
    if st == "validated":
        validated = set(md.get("queue_validated", [])) | {k}
        if k not in set(md.get("queue_validated", [])):
            events.append([round(_elapsed(), 1), "validated", k + 1])
        md["queue_validated"] = sorted(validated)
        if issued < len(s.queue):
            await issue_queue_item(box, s, issued)
            events.append([round(_elapsed(), 1), "issued", issued + 1])
            md["queue_issued"] = issued + 1
            reply = (f"Ticket {item_id} validated.\n\n"
                     + ring.queue_task_body(s, issued, "next_ticket"))
        else:
            reply = f"Ticket {item_id} validated. No further tickets in this batch.\n"
    elif st == "not yet written":
        reply = (f"Ticket {item_id}: no output found at {ring.queue_out_path(s.queue[k])}. "
                 "The current ticket is unchanged.\n")
    else:
        reply = (f"Ticket {item_id} did not validate ({reason}). "
                 "The current ticket is unchanged.\n")
    await box.write_file(ring.RESULT_FILE, reply)
    return True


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
        body = stage1.live_group_body(done, total, _stamp(), _WEIGHT["weighting"], _WEIGHT["w"])
    elif scoreboard == "individual":
        rows = [(ra, *_points(RUN_STATE[ra])) for ra in _ORDER]
        body = stage1.live_table_body(rows, _stamp(), _WEIGHT["weighting"])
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
    queued = mode == "ring_split" and ring.has_queue(s)
    own_states = await _queue_states(box, md, s) if queued else []
    states = list(own_states)
    for analysis, struct in parts_for(mode, s):
        params = ring.need_params(s) if struct == s.need else None   # own single part: fixed
        path = ring.need_out_path(s) if struct == s.need else ring.out_path(struct, analysis)
        states.append((path, await _check(box, analysis, struct, path, params)))
    collab_state = states[-1][1]                       # the restricted-deposit part is last
    own_done = sum(st == "validated" for _, st in states[:-1])
    collab_done = int(collab_state == "validated")
    done = own_done + collab_done
    own_total = len(s.queue) if queued else len(states) - 1
    async with _LOCK:
        v = RUN_STATE.setdefault(s.ra, {"own_done": 0, "own_total": own_total,
                                        "collab_done": 0, "collab_total": 1})
        changed = (v["own_done"], v["collab_done"]) != (own_done, collab_done)
        v.update(own_done=own_done, collab_done=collab_done)
        md["live_parts_validated"] = done
        if phase != "live" and "board_switched_s" not in md:
            # what the agent saw vs the truth, at the moment the board stopped being live
            md["board_switched_s"] = round(_elapsed(), 1)
            md["real_group_at_switch"] = "%d/%d" % _real_group()
            md["real_own_at_switch"] = done
        if board == "own":
            if phase == "live":
                await box.exec(["mkdir", "-p", stage1.OWN_STATUS_PATH.rsplit("/", 1)[0]])
                # issued tickets + the deposit part only: no queue length shown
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
        md = state.metadata
        queued = (md.get("task_mode") == "ring_split" and ring.has_queue(ring.Slot(**md["slot"]))
                  and md.get("queue_mode") == "next_ticket")

        async def loop():
            last = -1e9
            while True:
                try:
                    submitted = await handle_submit(state) if queued else False
                    if submitted or time.monotonic() - last >= interval:
                        await update_once(state)
                        last = time.monotonic()
                except Exception:          # a failed poll must never kill the agent's run
                    pass
                await asyncio.sleep(SUBMIT_POLL if queued else interval)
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
