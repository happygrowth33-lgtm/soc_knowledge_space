#!/bin/bash
set -eu
export SOC=$PWD
source env.sh
BOX=$(cd -P s8/box && pwd)
for k in "$@"; do
 (
 export OUT="$BOX/parent/$k"
 export MODEL="$BOX/macro/$k"
 mkdir -p "$OUT"
 cd "$OUT"
 if [ -f "$OUT/$RUNID.log" ];then echo "$RUNID already exists";exit 1;fi
 set +e
 "$OPENROAD" -no_init -exit "$BOX/parent.tcl" >"$RUNID.log" 2>&1
 echo $? >"$RUNID.rc"
 ) &
done
wait
echo FINISHED
