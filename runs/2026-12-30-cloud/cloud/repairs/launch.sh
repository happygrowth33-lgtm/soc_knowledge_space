#!/bin/bash
set -eu
start() {
    (set +e; bash repairs/eco.sh "$@" > "results/$1.out" 2>&1; echo $? > "results/$1.rc") &
}
start local_cluster both_cluster 0
start local_fill fill_timing 32
start local_both both_timing 42
start local_pre pre_timing 0
wait
