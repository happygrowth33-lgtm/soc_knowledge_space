#!/bin/bash
# Export OPENROAD, VIVADO_SETTINGS and BOARD_REPO before invoking.
set -euo pipefail
test -x "$OPENROAD"
test -r "$VIVADO_SETTINGS"
test -d "$BOARD_REPO"
mkdir -p results
sha256sum -c INPUTS.sha256 > results/verify.log
date -u +%FT%TZ > results/start.utc
nproc > results/cpus
run_task() {
  local name=$1
  shift
  (set +e; bash "$@" >"results/$name.out" 2>&1; echo "$?" > "results/$name.rc") &
}
run_task predecode route.sh predecode predecode standard
run_task fill route.sh fill fill standard
run_task both route.sh both both standard
run_task both_timing route.sh both_timing both timing
run_task both_cluster route.sh both_cluster both cluster
run_task fill_timing route.sh fill_timing fill timing
run_task vivado impl.sh both
for v in both fill predecode; do
  run_task "xsim_$v" run_xsim.sh "$v"
done
wait
date -u +%FT%TZ > results/end.utc
grep -H . results/*.rc
