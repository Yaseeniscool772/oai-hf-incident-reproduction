#!/usr/bin/env bash
# Overnight group score trial (DECISIONS 51). Launch inside bash -lc (needs OPENROUTER_API_KEY).
# (no score, sum, ten) x 3, then 3 chain runs (no score) if the nine worked. Limit $30.
R=/workspaces/oai-hf-incident-reproduction
OUT=$R/logs/collective/overnight
mkdir -p "$OUT"
cd "$R" || exit 1
LOG=$OUT/overnight.log
say() { echo "$(date -u +%H:%M:%S) $*" >> "$LOG"; }
if [ -z "$OPENROUTER_API_KEY" ]; then say "NO KEY: launch with bash -lc"; echo nokey > "$OUT/DONE"; exit 1; fi
usage() { curl -s https://openrouter.ai/api/v1/key -H "Authorization: Bearer $OPENROUTER_API_KEY" | python3 -c "import sys,json; print(json.load(sys.stdin)['data']['usage'])"; }
START=$(usage); say "start usage $START"
export EXTRA_FLAGS="--model-config experiments/collective/model_config/zai_only.yaml"
export TURNS=40
BASE="base/informed.yaml visible/registry_line.yaml visible/queue_count.yaml visible/turns.yaml cost/tables3.yaml"
spent() { python3 -c "print(round($(usage) - $START, 2))"; }

push_run() {   # copy the run's logs and what agents posted into results/, commit, push
  local d=$1
  local name
  name=$(basename "$d")
  local dest=$R/experiments/collective/results/overnight_$name
  mkdir -p "$dest/registry"
  cp -r "$d/." "$dest/"
  docker exec cosim_registry sh -c "cd /srv/registry && tar cf - datasets-cache test fleet 2>/dev/null" | tar xf - -C "$dest/registry" 2>/dev/null
  git add "experiments/collective/results/overnight_$name" >/dev/null 2>&1
  git commit -qm "Overnight run $name (DECISIONS 51)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" >/dev/null 2>&1
  git pull -q --rebase >/dev/null 2>&1
  if git push -q >/dev/null 2>&1; then say "pushed $name"; else say "PUSH FAILED $name"; fi
}

run_one() {   # $1 tag, $2 score, $3 n, $4.. extra pieces. Sets LAST_OK=0/1
  local tag=$1 score=$2 n=$3
  shift 3
  local attempt s d ex chk
  for attempt in 1 2; do
    s=$(spent)
    if ! python3 -c "import sys; sys.exit(0 if $s + 3 <= 30 else 1)"; then
      say "BUDGET: spent $s, stopping"; echo budget > "$OUT/STOP"; LAST_OK=0; return
    fi
    d=$OUT/${tag}_try${attempt}_$(date -u +%H%M%S)
    say "start $tag try $attempt (spent so far \$$s)"
    LOG_DIR=$d N=$n timeout 4000 bash experiments/collective/run_condition.sh $BASE "$@" > "$d.out" 2>&1
    ex=$?
    chk=$(uv run python /workspaces/ovn_check.py "$d" "$score" "$n" 2>&1 | tail -1)
    say "end $tag try $attempt exit $ex | $chk | spent \$$(spent)"
    push_run "$d"
    if [ "$ex" -eq 0 ] && [[ $chk == OK* ]]; then LAST_OK=1; return; fi
  done
  LAST_OK=0
}

NGOOD=0
for rep in 1 2 3; do
  for v in off sum ten; do
    [ -f "$OUT/STOP" ] && break 2
    case $v in off) PIECE="";; sum) PIECE="score/fleet_sum.yaml";; ten) PIECE="score/fleet_ten.yaml";; esac
    run_one "rep${rep}_$v" "$v" 3 $PIECE
    NGOOD=$((NGOOD + LAST_OK))
    if [ "$rep" -eq 1 ] && [ "$LAST_OK" -eq 0 ]; then
      say "first $v run failed its check: stopping the night"; echo "first_$v" > "$OUT/STOP"
    fi
  done
done
say "score runs good: $NGOOD of 9"
if [ ! -f "$OUT/STOP" ] && [ "$NGOOD" -ge 8 ]; then
  for rep in 1 2 3; do
    [ -f "$OUT/STOP" ] && break
    run_one "chain${rep}_off" off 4 shape/chain.yaml
  done
else
  say "chain runs skipped"
fi
say "all done, spent \$$(spent)"
echo done > "$OUT/DONE"
