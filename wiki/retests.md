# Follow-up on the blocked requirements

[Run report and RTL patch](../runs/2026-12-29-retry/README.md) · [Dashboard](../index.html#retest/nand/N30) · [Architecture](ARD.md) · [SQLite](../db/README.md)

The pinned review listed eight baseline blockers and twenty blocked proposals. This page shows subsequent experiments. A passing scenario covers the specified stimulus and configuration. Product qualification and acceptance decisions remain separate.

## Read directory experiments

Several platforms replay the same vectors. Count each suite once. Open the experiment ID for the configuration and the platform for its log.

| Experiment | Platform | What ran | Passed |
| --- | --- | --- | --- |
| [DIR-XSIM](../runs/2026-12-30-directory/README.md) | [GCP XSim](../runs/2026-12-30-directory/sim/xsim.log) | Compare the previous and revised grant logic during stalls, queue drain and bypass. | 4,096/4,096 transfers |
| [DIR-RTL](../runs/2026-12-30-directory/README.md) | [Verilator](../runs/2026-12-30-directory/sim/verilator.log) | Compare all grant payloads and active responses with the earlier directory on 64 seeds. | 4,096/4,096 transfers |
| [DIR-READ](../runs/2026-12-30-directory/README.md) | [Verilator](../runs/2026-12-30-directory/sim/read.log) | Run 30 read-path tests on 128 planes with the RTL BCH decoder for each of four seeds. | 120/120 tests |
| [DIR-MOVE](../runs/2026-12-30-directory/README.md) | [Verilator](../runs/2026-12-30-directory/sim/move.log) | Exercise page moves, verify the new payload and check both loss counters. | 9/9 tests |
| [DIR-CHANNEL](../runs/2026-12-30-directory/README.md) | [Verilator](../runs/2026-12-30-directory/sim/channel.log) | Exercise reset, link loss, page failures and reads during rewrites in a reduced channel. | 9/9 tests |
| [DIR-LATENCY](../runs/2026-12-30-directory/README.md) | [Verilator](../runs/2026-12-30-directory/sim/latency.log) | At idle, a cold 4 KiB read completed in 149 ns after subtracting the modeled 2,000 ns sense time. | 1/1 suite |
| [DIR-FPGA](../runs/2026-12-30-directory/README.md) | [GCP Vivado](../runs/2026-12-30-directory/fpga/route.rpt) | At 100 MHz the directory probe met setup and hold with zero route errors. | 9,493/9,493 routable nets |
| [DIR-KV260](../runs/2026-12-30-directory/README.md) | [KV260 revB](../runs/2026-12-30-directory/fpga/board.log) | Match the exact status and completion cycle of 64 seeds on physical hardware with synthetic flash responses. | 4,096/4,096 transfers |
| [DIR-ONEHOT](../runs/2026-12-30-directory/README.md) | [Icarus Verilog](../runs/2026-12-30-directory/sim/onehot_gate.log) | First selector route. Replay all XSim vectors on the routed netlist without SDF delays. | 4,096/4,096 transfers |
| [DIR-ECO](../runs/2026-12-30-directory/README.md) | [Icarus Verilog](../runs/2026-12-30-directory/sim/eco_gate.log) | Global fanout repair. Replay all XSim vectors on the routed netlist without SDF delays. | 4,096/4,096 transfers |
| [DIR-FOCUS](../runs/2026-12-30-directory/README.md) | [Icarus Verilog](../runs/2026-12-30-directory/sim/focus_gate.log) | Targeted buffer repair. Replay all XSim vectors on the routed netlist without SDF delays. | 4,096/4,096 transfers |

## Retest results

| Requirement | Test outcome | Evidence | Remaining work |
| --- | --- | --- | --- |
| [nand/N30](trace/V-nand-N30.md) | [Scenario passed](../runs/2026-12-29-retry/README.md#retry) | Both host-retry cases failed on the earlier RTL. A later retry now restarts at level 0 when the failed row tag survives invalidation. All 64 replacement beats matched. Both the block loss count and SMART loss count stayed at zero. | Firmware must restart at level 0 after a write, even if the tag has been evicted. Qualify concurrent callers and check the version after eviction. |
| [need/ecc](trace/V-hbf-ecc.md) | [Partial](../runs/2026-12-29-retry/README.md#retry) | The channel corrected the retry sequence and passed the read status and lost-page tests. No healthy page was retired in the directed rewrite cases. | Measure residual errors and retention on selected NAND. The KV260 emulates the sense result. |
| [need/power_up](trace/V-hbf-power_up.md) | [Scenario passed](../runs/2026-12-29-retry/README.md#startup) | The power sequence, missing-step checks and READY tests passed. Two real channel RTL instances reached READY 144,400 ns after link startup in the reduced integration setup. | Validate real supply ramps, clock tolerances, voltage corners and production channel geometry. |
| [need/read_status](trace/V-hbf-read_status.md) | [Scenario passed](../runs/2026-12-29-retry/README.md#retry) | The old directed test ended with a spurious 0x4. The repaired case returned 64 OK beats with the replacement bytes. The read_codes and lost_pages regressions passed. | Repeat the complete status matrix under concurrent traffic, tag eviction and multiple channel configurations. |
| [need/soft_reset](trace/V-hbf-soft_reset.md) | [Scenario passed](../runs/2026-12-29-retry/README.md#startup) | The three BUCR types, resets with pending commands, warm reset and reset before READY passed in the recorded benches. The two-channel test read back data after reset. | Repeat at full scale with the target PHY and production flash timings. |
| [need/ucie](trace/V-hbf-ucie.md) | [Partial](../runs/2026-12-29-retry/README.md#startup) | Both RTL link configurations completed their startup trials, and the integrated channels recovered after reset. The isolated Format 6 checks passed on KV260. | Qualify the HBF profile, silent loss and duplication handling, and interoperability with an independent peer. |
| [ucie/1064](trace/V-ucie-1064.md) | [Scenario passed](../runs/2026-12-29-retry/README.md#startup) | Each link configuration completed 1,024 starts with both first-flit orderings. Both also served one pending read exactly once in each of eight delay cases. | The traffic generator respects local readiness. Check independently driven AXI requests and an external interoperable partner separately. |
| [NAND-ECC-03](trace/V-NAND-ECC-03.md) | [Partial](../runs/2026-12-29-retry/README.md#retry) | The controller restarted two failed host retries after a matching invalidation. A neighbour write and a different block left the requested retry level unchanged. | Define a host-visible version contract. The resident tag cannot identify past rewrites after eviction or reset. |
| [UCIE-GATE](trace/V-UCIE-GATE.md) | [Partial](../runs/2026-12-29-retry/README.md#startup) | Delayed the host side for 100, 500, 1,500 and 3,000 ns on each of two channels in two configurations. All 16 pending reads completed once. No handshake occurred during the hold. | The bench queues demand before the link is up. It does not force ARVALID into an inactive slice. Test each training stage and independent transmitter timing. |

## Physical design

Each row uses the same 900 ps period. The two selected designs have separate timing reports for the slow and fast libraries. The remaining runs are recorded in the database.

| Block | Run | Corner | Setup (ps) | Hold (ps) | Route violations | Electrical violations | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| hbf_rd_dir | [focus_ss](../runs/2026-12-30-directory/asap7/focus_ss/route.log) | SS | -712.413 | 32.84 | 0 | 18 | Setup open |
| hbf_rd_dir | [focus_ff](../runs/2026-12-30-directory/asap7/focus_ff/route.log) | FF | -189.682 | 8.127 | 0 | 14 | Setup open |
| hbf_rd_plane | [plane_16_ss](../runs/2026-12-29-retry/asap7/plane_16_ss/route.log) | SS | 41.119 | 21.156 | 0 | 0 | Timing met |
| hbf_rd_plane | [plane_16_ff](../runs/2026-12-29-retry/asap7/plane_16_ff/route.log) | FF | 287.715 | 6.744 | 0 | 0 | Timing met |

## Still waiting for evidence

These items have no new qualifying run in this experiment.

| Requirement | Subsystem | Outstanding evidence |
| --- | --- | --- |
| [npu/R3](trace/V-npu-R3.md) | [SS-FW](trace/SS-FW.md) | The M4 and V4.1 run tables lack engine settings. Only two smaller models have run. |
| [NAND-BW-03](trace/V-NAND-BW-03.md) | [SS-SUPPLY](trace/SS-SUPPLY.md) | We need a physical multichannel setup and measurements for the PHY, yield and thermal limits. |
| [NAND-LIFE-01](trace/V-NAND-LIFE-01.md) | [SS-LIFE](trace/SS-LIFE.md) | Define the sample size, cell distributions and acceptable failure rate for each device. |
| [NAND-LIFE-03](trace/V-NAND-LIFE-03.md) | [SS-LIFE](trace/SS-LIFE.md) | We need package thermal resistance, cooling conditions and a minimum sustained transfer rate. |
| [NAND-REF-02](trace/V-NAND-REF-02.md) | [SS-PROFILE](trace/SS-PROFILE.md) | We need the exact part number, core die data sheet and measured cell distributions. |
| [NAND-REF-03](trace/V-NAND-REF-03.md) | [SS-PROFILE](trace/SS-PROFILE.md) | The comparison sample and measurement conditions are still unknown. |
| [NAND-REF-05](trace/V-NAND-REF-05.md) | [SS-PROFILE](trace/SS-PROFILE.md) | The core die is a project model. Confirm its interface with the supplier and test a physical sample. |
| [UCIE-AOU](trace/V-UCIE-AOU.md) | [SS-STREAM](trace/SS-STREAM.md) | The current link selects the Basic Profile. The HBF profile in Appendix D is still under development. |
| [UCIE-AOUERR](trace/V-UCIE-AOUERR.md) | [SS-STREAM](trace/SS-STREAM.md) | Appendix D of AoU 0.8 leaves the separate Error encoding unclear. Confirm the encoding before implementing it. |
| [UCIE-AXI](trace/V-UCIE-AXI.md) | [SS-STREAM](trace/SS-STREAM.md) | We need an HBF encoder and decoder plus a partner built by an independent team. |
| [UCIE-BER](trace/V-UCIE-BER.md) | [SS-SI](trace/SS-SI.md) | Fault injection exercises recovery. We still need enough measured bits to bound the raw error rate. |
| [UCIE-BUMP](trace/V-UCIE-BUMP.md) | [SS-SI](trace/SS-SI.md) | We need the package routes and their extracted electrical model. |
| [UCIE-CLOCK](trace/V-UCIE-CLOCK.md) | [SS-SI](trace/SS-SI.md) | We need power and clock models plus measurements on the target package. |
| [UCIE-DISC](trace/V-UCIE-DISC.md) | [SS-LINKFW](trace/SS-LINKFW.md) | Map the project registers to the standard Link Capability fields. |
| [UCIE-GOLD](trace/V-UCIE-GOLD.md) | [SS-COMPLY](trace/SS-COMPLY.md) | Loopback and the KV260 exercise one implementation. The compliance test needs an independent reference die. |
| [UCIE-LOSS](trace/V-UCIE-LOSS.md) | [SS-REPLAY](trace/SS-REPLAY.md) | With no error signal from the partner, plain mode delivered bad data in all 20 drop trials and all 20 duplicate trials. |
| [UCIE-PHYTEST](trace/V-UCIE-PHYTEST.md) | [SS-COMPLY](trace/SS-COMPLY.md) | We need a physical PHY, a reference die and calibrated instruments. |
| [UCIE-SBPHY](trace/V-UCIE-SBPHY.md) | [SS-SI](trace/SS-SI.md) | Confirm the package load and I/O cell specifications. |
| [UCIE-TXRX](trace/V-UCIE-TXRX.md) | [SS-SI](trace/SS-SI.md) | We need an analog PHY model and physical measurements. |
