#!/bin/bash
# Run from a new directory produced by prepare.sh on a Linux worker.
set -euo pipefail
test ! -e results
bash matrix.sh
for task in predecode fill both both_timing both_cluster fill_timing vivado xsim_both xsim_fill xsim_predecode; do
    test "$(cat "results/$task.rc")" = 0
done
bash route.sh pre_timing predecode timing
bash route.sh onehot_timing onehot timing
bash addon/negative.sh
bash repairs/launch.sh
for task in local_cluster local_fill local_both local_pre; do
    test "$(cat "results/$task.rc")" = 0
done
for v in predecode fill both both_timing both_cluster fill_timing pre_timing onehot_timing local_cluster local_fill local_both local_pre; do
    python3 addon/period.py "$v"
    bash addon/parallel.sh "$v"
done
