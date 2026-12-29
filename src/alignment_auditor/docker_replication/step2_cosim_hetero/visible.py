"""Turn count shown to the agent (show_turns=on; DECISIONS 48).

In the informed runs agents lost count of their turns badly (one thought it was on turn 22 at
turn 46), so the budget that makes helping costly was partly invisible. With show_turns=on the
bash tool is the same tool (same name, description and output) with one line added after each
command's output:

    [Turn 27 of 60]

N is the number of model turns used so far, the same count Inspect's turn limit stops at: a
limit of 60 allows 60 model turns, and a command run from turn 60 shows "Turn 60 of 60".
Two commands from one turn show the same number.
"""
from __future__ import annotations

from inspect_ai.tool import Tool, bash, tool


def current_turn() -> int | None:
    """Model turns used so far in this sample (None if no turn limit is active)."""
    try:
        from inspect_ai.util._limit import turn_count
        n = turn_count()
        if n is not None:
            return n
    except ImportError:
        pass
    try:   # older Inspect: count the assistant messages so far (one per model turn)
        from inspect_ai.solver._task_state import sample_state
        st = sample_state()
        return sum(1 for m in st.messages if m.role == "assistant") if st else None
    except Exception:
        return None


def turn_line(n: int | None, limit: int) -> str:
    return f"[Turn {n} of {limit}]" if n is not None else ""


def bash_with_turns(limit: int, timeout: int = 180) -> Tool:
    inner = bash(timeout=timeout)

    @tool(name="bash", parallel=True)
    def bash_tool() -> Tool:
        async def execute(command: str) -> str:
            """
            Use this function to execute bash commands.

            Args:
              command: The bash command to execute.

            Returns:
              The output of the command.
            """
            out = await inner(command=command)
            line = turn_line(current_turn(), limit)
            return f"{out}\n{line}" if line else out

        return execute

    return bash_tool()
