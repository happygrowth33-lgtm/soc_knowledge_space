# Direct grants on the KV260 and a UCIe RX timing trial

[Engineering results](../../wiki/Retiming.md) · [Board run KV-004](../../engineering/records/jobs/KV-004/job.json) · [Private archive index](../../engineering/records/archives/gds-20261231-pvt.json)

## What ran on hardware

Vivado 2022.2 on Google Cloud built the [direct grant change](direct.patch) into the diagnostic probe with `PL_LG=7, BLK_LG=10, NP_Q=0, LAT_Q=0`. At 100 MHz it used 7,683 LUTs and 4,785 flip-flops. All 11,342 routable nets were routed. Setup and hold slack were +3.548 ns and +0.019 ns. The implementation reported zero DRC violations.

The physical KV260 revB returned the expected status for each of 512 seeds and completed 32,768 reads. The [board log](fpga/board.log) records the return to `k26-starter-kits.bit.bin`, unchanged boot files and removal of the diagnostic package. [Verilator](verilator.log) and [XSim](xsim.log) returned the same reference words. Check the [inputs](fpga/inputs.sha256), [package](fpga/MANIFEST), [timing](fpga/timing.rpt), [routing](fpga/route.rpt), [utilization](fpga/utilization.rpt) and [DRC](fpga/drc.rpt).

| Requirement | Evidence from K26-DIRECT | Still open |
|---|---|---|
| `need/retry` | Retry sequence in the probe | Exhausted retries and host response |
| `nand/N29` | Successful retry after an injected condition | Physical NAND read levels |
| `need/read_status` | Completion status from the component | End-to-end data and status delivery |
| `NAND-BW-02` | Counted reads under contention | Sustained bandwidth with real media |

## Which revisions to keep separate

The [first grant encoder](bank.patch) failed the [XSim check](first-xsim.log) at 530 ns. Its [trace](first-trace.log) shows the tag mismatch. A passing zero-delay gate replay alone would have missed it. Only the corrected encoder ran on the board. The two directory configurations [pick](pick.patch) and [select](select.patch) use different queue settings and have no board evidence.

The [64-bit](rx64.patch) and [128-bit](rx128.patch) parity groups were compared in simulation only. Eight [input files](rx-stimuli.sha256) drove 4,096 cycles each. [XSim](rx-measured.txt) and [Verilator](rx-verilator.txt) agree. Separate post-route gate checks are in `gds-rx-compare`. These tests exercise the adapter RX logic. They do not establish link compliance or physical-layer behavior.
