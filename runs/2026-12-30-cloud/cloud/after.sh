#!/bin/bash
set -eu
after() {
    local v=$1
    while [[ ! -f results/$v.rc ]]; do sleep 5; done
    [[ $(cat results/$v.rc) == 0 ]] || return 1
    (set +e; python3 addon/period.py "$v" > "results/$v/period.jsonl" 2> "results/$v/period.err"
     echo $? > "results/$v.period.rc") &
    (set +e; bash addon/replay.sh "$v" > "results/$v.gate.out" 2>&1
     echo $? > "results/$v.gate.rc") &
    wait
}
for v in "$@"; do after "$v" & done
wait
