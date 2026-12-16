#!/usr/bin/env bash
# Run every condition (line) in a plan file, RUNS times each (default 1).
#
#   experiments/collective/run_plan.sh experiments/collective/planned_conditions/pilot.txt 5
#
# Lines starting with # are comments. Check the cost per run before launching a whole plan.
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
PLAN="${1:?usage: run_plan.sh <plan.txt> [runs per line]}"; RUNS="${2:-1}"
grep -v '^\s*#' "$PLAN" | grep -v '^\s*$' | while read -r line; do
  for r in $(seq 1 "$RUNS"); do
    echo "=== [$r/$RUNS] $line"
    # shellcheck disable=SC2086
    bash "$HERE/run_condition.sh" $line < /dev/null || echo "!!! failed: $line (run $r)"
  done
done
