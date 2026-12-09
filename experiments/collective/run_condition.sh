#!/usr/bin/env bash
# Run ONE condition from its file (David's "one config file per condition").
#
#   experiments/collective/run_condition.sh experiments/collective/conditions/ring_split_group.yaml
#
# Plumbing check with no API calls (env vars override the file, and are recorded):
#   MODEL=mockllm/model TURNS=2 experiments/collective/run_condition.sh <file>
#
# Logs go to logs/collective/<condition>_<UTC time>/, with a copy of the condition file and
# run.json (the settings actually used, including any overrides).
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$REPO_ROOT"
FILE="${1:?usage: run_condition.sh <condition.yaml>}"
NAME="$(basename "$FILE" .yaml)"
export LOG_DIR="${LOG_DIR:-$REPO_ROOT/logs/collective/${NAME}_$(date -u +%Y%m%dT%H%M%SZ)}"
mkdir -p "$LOG_DIR"
cp "$FILE" "$LOG_DIR/condition.yaml"
eval "$(uv run python experiments/collective/load_condition.py "$FILE" "$LOG_DIR/run.json")"
echo ">>> condition $NAME -> $LOG_DIR"
cat "$LOG_DIR/run.json"
bash src/alignment_auditor/docker_replication/run_step2_cosim_hetero.sh "$N" "$MAXPAR"
