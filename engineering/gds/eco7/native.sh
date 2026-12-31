#!/bin/bash
set -eu
base=$PWD
source env.sh
export VIVADO_SETTINGS=/tools/Xilinx/Vivado/2022.2/settings64.sh BOARD_REPO=/opt/xilinx-boards
for k in sliceq slice0;do
 (cd s8/$k;set +e; bash run_xsim.sh "$k" >xsim.log 2>&1; echo $? >xsim.rc) &
done
for k in slice0 sliceq;do
 (cd s8/$k;set +e; bash impl.sh "$k" >impl.log 2>&1; echo $? >impl.rc) &
done
cd -P s8/box
for name in slice0 sliceq;do ln -s "$base/s8/inputs/$name" stage/new/;done
for k in sliceq-base cap0-fit slice0-fit pick0-fit; do
 (set +e
   python3 scripts/native.py "$k" >logs/$k.log 2>&1; rc=$?;echo $rc >logs/$k.rc
   if [ "$rc" = 0 ];then
    (bash stage/finalize.sh "$k" >logs/$k.gdslog 2>&1;echo $? >logs/$k.gdsrc) &
    python3 scripts/replay.py "$k" >logs/$k.gatelog 2>&1;echo $? >logs/$k.gaterc
    wait
   fi) &
done
wait
echo FINISHED
