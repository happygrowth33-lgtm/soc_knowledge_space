#!/bin/bash
set -eu
export ESTIMATE=1
for view in SS FF;do
 bash s8/box/proceed.sh adapter routed checked-$view room units $view units.tcl &
 bash s8/box/proceed.sh read guides checked-$view initial units $view units.tcl &
 bash s8/box/proceed.sh data guides checked-$view diam units $view units.tcl &
done
wait
