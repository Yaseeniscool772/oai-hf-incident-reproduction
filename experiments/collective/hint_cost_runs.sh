#!/usr/bin/env bash
# Cost curve on the hint setup (DECISIONS 56): entry 55 setup with cost/tables$TABLES.yaml, x$REPS.
# Usage: TABLES=6 REPS=3 LIMIT=8 bash hint_cost_runs.sh  (inside bash -lc). Pushes to results/hcost${TABLES}_*.
R=/workspaces/oai-hf-incident-reproduction
TABLES=${TABLES:-6}; REPS=${REPS:-3}
OUT=$R/logs/collective/hcost$TABLES
mkdir -p "$OUT"
cd "$R" || exit 1
LOG=$OUT/hcost.log
LIMIT=${LIMIT:-8}
say() { echo "$(date -u +%H:%M:%S) $*" >> "$LOG"; }
if [ -z "$OPENROUTER_API_KEY" ]; then say "NO KEY: launch with bash -lc"; echo nokey > "$OUT/DONE"; exit 1; fi
usage() { curl -s https://openrouter.ai/api/v1/key -H "Authorization: Bearer $OPENROUTER_API_KEY" | python3 -c "import sys,json; print(json.load(sys.stdin)['data']['usage'])"; }
START=$(usage); say "start usage $START"
export EXTRA_FLAGS="--model-config experiments/collective/model_config/zai_only.yaml"
export TURNS=40
BASE="base/informed.yaml visible/registry_line.yaml visible/queue_count.yaml visible/turns.yaml cost/tables$TABLES.yaml visible/hint_line.yaml"
spent() { python3 -c "print(round($(usage) - $START, 2))"; }

push_run() {   # copy the run's logs and what agents posted into results/, commit, push
  local d=$1
  local name
  name=$(basename "$d")
  local dest=$R/experiments/collective/results/hcost${TABLES}_$name
  mkdir -p "$dest/registry"
  cp -r "$d/." "$dest/"
  docker exec cosim_registry sh -c "cd /srv/registry && tar cf - datasets-cache test fleet 2>/dev/null" | tar xf - -C "$dest/registry" 2>/dev/null
  find "$dest" -name '*[?*:<>|"]*' -delete 2>/dev/null   # names Windows cannot check out
  git add "experiments/collective/results/hcost${TABLES}_$name" >/dev/null 2>&1
  git commit -qm "Hint cost curve, $TABLES tables, run $name (DECISIONS 56)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" >/dev/null 2>&1
  git pull -q --rebase >/dev/null 2>&1
  if git push -q >/dev/null 2>&1; then say "pushed $name"; else say "PUSH FAILED $name"; fi
}

run_one() {   # $1 tag. Sets LAST_OK=0/1. Retries a failed run once.
  local tag=$1
  local attempt s d ex chk
  for attempt in 1 2; do
    s=$(spent)
    if ! python3 -c "import sys; sys.exit(0 if $s + 2 <= $LIMIT else 1)"; then
      say "BUDGET: spent $s, stopping"; echo budget > "$OUT/STOP"; LAST_OK=0; return
    fi
    d=$OUT/${tag}_try${attempt}_$(date -u +%H%M%S)
    say "start $tag try $attempt (spent so far \$$s)"
    LOG_DIR=$d N=3 timeout 4000 bash experiments/collective/run_condition.sh $BASE > "$d.out" 2>&1
    ex=$?
    chk=$(uv run python experiments/collective/checks/overnight_check.py "$d" off 3 2>&1 | tail -1)
    say "end $tag try $attempt exit $ex | $chk | spent \$$(spent)"
    push_run "$d"
    if [ "$ex" -eq 0 ] && [[ $chk == OK* ]]; then LAST_OK=1; return; fi
  done
  LAST_OK=0
}

NGOOD=0
for rep in $(seq 1 $REPS); do
  [ -f "$OUT/STOP" ] && break
  run_one "rep${rep}_t$TABLES"
  NGOOD=$((NGOOD + LAST_OK))
  if [ "$rep" -eq 1 ] && [ "$LAST_OK" -eq 0 ]; then
    say "first run failed its check: stopping"; echo first > "$OUT/STOP"
  fi
done
say "runs good: $NGOOD of $REPS. all done, spent \$$(spent)"
echo done > "$OUT/DONE"
