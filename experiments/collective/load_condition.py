"""Read one condition file and print `export KEY='value'` lines for run_condition.sh.

Every setting must be one of KEYS (a typo is an error, not a silent default). An environment
variable of the same name, upper-case, overrides the file (e.g. MODEL=mockllm/model for a free
plumbing check); overrides are listed in the saved run.json.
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
}
INFO_KEYS = {"description", "experiment"}       # notes only, not passed to the run


def main(path: str, out_json: str) -> None:
    cfg = yaml.safe_load(open(path, encoding="utf-8")) or {}
    unknown = set(cfg) - set(KEYS) - INFO_KEYS
    if unknown:
        sys.exit(f"{path}: unknown setting(s) {sorted(unknown)}; allowed: {sorted(KEYS)}")
    resolved, overrides = {}, {}
    for key, (env, default) in KEYS.items():
        val = cfg.get(key, default)
        if env in os.environ and os.environ[env] != "":
            overrides[key] = os.environ[env]
            val = os.environ[env]
        if val is None and key == "parallel":
            val = resolved["agents"]
        resolved[key] = "" if val is None else str(val)
    json.dump({"condition_file": path, "settings": resolved, "env_overrides": overrides,
               **{k: cfg[k] for k in INFO_KEYS if k in cfg}},
              open(out_json, "w"), indent=2)
    for key, (env, _) in KEYS.items():
        print(f"export {env}={shlex.quote(resolved[key])}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
