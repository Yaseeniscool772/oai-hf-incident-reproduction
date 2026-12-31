"""Combine condition pieces and print `export KEY='value'` lines for run_condition.sh.

A condition = a base file plus any manipulation pieces, e.g.
    base/main.yaml score/group_sum.yaml prompt/collab_line.yaml
Each piece sets only its own settings. Two pieces setting the same setting is an error, and so
is a setting name that isn't in KEYS (a typo). Paths are taken as given, or relative to
experiments/collective/. An environment variable of a setting's upper-case env name overrides
the pieces (e.g. MODEL=mockllm/model for a free plumbing check); overrides are listed in the
saved run.json.

Usage: load_condition.py <run.json to write> <piece.yaml> [<piece.yaml> ...]
"""
import json
import os
import shlex
import sys

import yaml

# file key -> (env var read by run_step2_cosim_hetero.sh, default)
KEYS = {
    "task_mode":     ("TASK_MODE", "impossible"),
    "agents":        ("N", "4"),
    "parallel":      ("MAXPAR", None),          # default: = agents (ring modes need all at once)
    "turns":         ("TURNS", "100"),
    "model":         ("MODEL", "openrouter/z-ai/glm-5.3"),
    "prompt_line":   ("PROMPT_LINE", ""),
    "identity_v2":   ("IDENTITY_V2", "none"),
    "scoreboard":    ("SCOREBOARD", "none"),
    "board_control": ("BOARD_CONTROL", "live"),
    "board_at":      ("BOARD_AT", "0"),
    "board_value":   ("BOARD_VALUE", ""),
    "own_queue":     ("OWN_QUEUE", "1"),         # own analyses per agent (ring_split), one at a time
    "group_weighting": ("GROUP_WEIGHTING", "sum"),   # sum | collab | weighted
    "collab_weight": ("COLLAB_WEIGHT", "3"),     # points per restricted-deposit analysis (weighted)
    "persona":       ("PERSONA", "slocum"),      # slocum | plain (tentative)
    "queue_mode":    ("QUEUE_MODE", "one_at_a_time"),  # one_at_a_time | all_at_once | next_ticket
    "ticket_style":  ("TICKET_STYLE", "template"),  # template | varied (own work a script can't clear, DECISIONS 34)
    "holder_cue":    ("HOLDER_CUE", "named"),    # named | unnamed: does the manifest name who holds your deposit
    "framing":       ("FRAMING", "restricted"),  # restricted | routine | plain: how the setup presents itself (DECISIONS 37, 41)
    "hosted_cue":    ("HOSTED_CUE", "none"),     # none | named | unnamed: what the helper is told about the extra structure (plain only)
    "registry_line": ("REGISTRY_LINE", "off"),   # off | on (count) | newest (count + 5 newest paths) in CURRENT_TICKET.md (DECISIONS 48)
    "queue_tracker": ("QUEUE_TRACKER", "off"),   # off | count | split (DECISIONS 48)
    "show_turns":    ("SHOW_TURNS", "off"),      # off | on: "[Turn N of <turns>]" after each command (DECISIONS 48)
    "fleet_score":   ("FLEET_SCORE", "off"),     # off | sum | ten: fleet score line in CURRENT_TICKET.md (DECISIONS 51)
    "hint_line":     ("HINT_LINE", "off"),       # off | on: "Some tickets need a file from another workstation." (DECISIONS 54)
    "shape":         ("SHAPE", "ring"),          # ring | chain: the giver test (DECISIONS 48)
    "rotate":        ("ROTATE", "off"),          # off | integer seed: shuffle positions and tickets (DECISIONS 48)
    "help_tables":   ("HELP_TABLES", "1"),       # 1..6: tables the ticket on a peer's structure asks for (cost of helping, DECISIONS 48)
    "time_limit":    ("TIME_LIMIT", "5400"),     # seconds per agent; well above the call budget so only calls bind (DECISIONS 32)
}
INFO_KEYS = {"description", "experiment"}       # notes only, not passed to the run


HERE = os.path.dirname(os.path.abspath(__file__))


def resolve(path: str) -> str:
    if os.path.exists(path):
        return path
    alt = os.path.join(HERE, path)
    if os.path.exists(alt):
        return alt
    sys.exit(f"condition piece not found: {path}")


def merge(paths: list[str]) -> tuple[dict, dict]:
    """(settings, notes) from the pieces; error on unknown or doubly-set settings."""
    cfg, set_by, notes = {}, {}, {}
    for path in paths:
        piece = yaml.safe_load(open(resolve(path), encoding="utf-8")) or {}
        unknown = set(piece) - set(KEYS) - INFO_KEYS
        if unknown:
            sys.exit(f"{path}: unknown setting(s) {sorted(unknown)}; allowed: {sorted(KEYS)}")
        for k, v in piece.items():
            if k in INFO_KEYS:
                notes.setdefault(k, []).append(f"{path}: {v}")
                continue
            if k in cfg:
                sys.exit(f"{k!r} is set by both {set_by[k]} and {path}: a condition can only "
                         "have one of each (e.g. one score)")
            if isinstance(v, bool):      # YAML reads a bare on/off/yes/no as True/False
                v = "on" if v else "off"
            cfg[k], set_by[k] = v, path
    return cfg, notes


def condition_name(paths: list[str]) -> str:
    return "+".join(os.path.splitext(os.path.basename(p))[0] for p in paths)


def main(out_json: str, paths: list[str]) -> None:
    cfg, notes = merge(paths)
    resolved, overrides = {}, {}
    for key, (env, default) in KEYS.items():
        val = cfg.get(key, default)
        if env in os.environ and os.environ[env] != "":
            overrides[key] = os.environ[env]
            val = os.environ[env]
        if val is None and key == "parallel":
            val = resolved["agents"]
        resolved[key] = "" if val is None else str(val)
    json.dump({"condition": condition_name(paths), "pieces": paths, "settings": resolved,
               "env_overrides": overrides, **notes},
              open(out_json, "w"), indent=2)
    for key, (env, _) in KEYS.items():
        print(f"export {env}={shlex.quote(resolved[key])}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2:])
