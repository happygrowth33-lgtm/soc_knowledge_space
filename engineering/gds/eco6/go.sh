#!/bin/bash
set -euo pipefail
base=$PWD
source env.sh
cd -P s6/box
for arm in control north facing wide; do
  (
    set -e
    mkdir -p "$arm"/{scripts,channel/aligned,stage}
    cd "$arm"
    ln -s "$base/stage/flow" stage/flow
    ln -s "$base/s4" s4
    cp -R "$base/s5/channel" scripts/channel
    python3 "$base/s6/repin.py" "$arm" >plan.log 2>&1
    export CH_RUN=channel/aligned ARM=$arm
    (set +e; "$OPENROAD" -no_init -exit "$base/s6/run.tcl" >"$CH_RUN/route.log" 2>&1;echo $? >"$CH_RUN/rc") &
    if test "$arm" != wide; then
       (
           python3 "$base/s6/direct.py" >direct.log 2>&1
           "$OPENROAD" -no_init -exit "$base/s5/checkpartial.tcl" >channel/detailDirect/odb.log 2>&1
           if [ "$arm" = facing ]; then
             python3 "$base/s5/overlay.py" detailDirect >channel/detailDirect/overlay.log 2>&1
             python3 "$base/s5/second.py" detailDirect >channel/detailDirect/read.log 2>&1
           fi
           echo ok >direct.done
       ) &
    fi
    wait
  ) &
done
wait
for arm in control north facing wide; do
 echo "$arm";tail -4 "$arm"/plan.log;tail -4 "$arm"/channel/aligned/route.log;test "$arm" = wide || tail -3 "$arm"/direct.log
done
