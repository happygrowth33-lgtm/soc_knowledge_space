#!/bin/bash
set -e
source env.sh
cd -P s5/box
export CH_RUN=channel/$1 SOURCE_DB=channel/$2/$3.odb
if [ "$3" = grt ]; then export DRT=1; fi
mkdir -p "$CH_RUN"
ulimit -v 58593750
for i in {1..240};do if test -s "$SOURCE_DB";then sleep 4;break;fi;sleep 5;done
set +e
"$OPENROAD" -no_init -exit scripts/reroute.tcl >"$CH_RUN/route.log" 2>&1
echo $? >"$CH_RUN/rc"
tail -5 "$CH_RUN/route.log"
