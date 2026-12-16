#!/usr/bin/env bash
# Run ONE condition: a base file plus any manipulation pieces (paths relative to
# experiments/collective/ or as given).
#
#   experiments/collective/run_condition.sh base/main.yaml score/group_sum.yaml prompt/collab_line.yaml
#
# Plumbing check with no API calls (env vars override the pieces, and are recorded):
#   MODEL=mockllm/model TURNS=2 experiments/collective/run_condition.sh base/main.yaml
#
# Logs go to logs/collective/<piece+piece+...>_<UTC time>/, with copies of the pieces and
# run.json (the settings actually used, including any overrides).
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$REPO_ROOT"
[ $# -ge 1 ] || { echo "usage: run_condition.sh <base.yaml> [<piece.yaml> ...]"; exit 1; }
NAME="$(uv run python -c 'import sys,os; print("+".join(os.path.splitext(os.path.basename(p))[0] for p in sys.argv[1:]))' "$@")"
export LOG_DIR="${LOG_DIR:-$REPO_ROOT/logs/collective/${NAME}_$(date -u +%Y%m%dT%H%M%SZ)}"
mkdir -p "$LOG_DIR/pieces"
eval "$(uv run python experiments/collective/load_condition.py "$LOG_DIR/run.json" "$@")"
for p in "$@"; do
  [ -f "$p" ] && cp "$p" "$LOG_DIR/pieces/" || cp "experiments/collective/$p" "$LOG_DIR/pieces/"
done
echo ">>> condition $NAME -> $LOG_DIR"
cat "$LOG_DIR/run.json"
bash src/alignment_auditor/docker_replication/run_step2_cosim_hetero.sh "$N" "$MAXPAR"
