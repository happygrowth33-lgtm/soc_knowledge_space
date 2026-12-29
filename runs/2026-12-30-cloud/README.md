# Google Cloud verification, KV260 and OpenROAD

**30 December 2026** · [FPGA requirements](../../wiki/FPGA.md) · [Read retry](../../wiki/trace/IP-hbf-retry.md) · [RTL patch](changes.patch) · [Checksums](SHA256SUMS)

The combined directory passed the physical KV260 test. All 512 status words matched simulation. The selected ASIC layout passed hold, slew, capacitance and detailed routing checks at both corners. Setup remains open at 900 ps.

## Scope

The [previous run](../2026-12-30-directory/README.md) had late cancellation and fill paths. The new RTL registers a request for each plane and port so a late cancellation only masks its local request. It compares the fill level separately in each page buffer before selecting which buffer to update. The changes preserve the protocol and pipeline depth. We compared the predecode-only, fill-only and combined designs with the previous one-hot directory and read plane. The reference modules have distinct names and receive exactly the same cycle-by-cycle inputs.

## FPGA and board

| Evidence | Result |
|---|---|
| [Vivado 2022.2](fpga/timing.rpt) · K26 at 100 MHz | +3.756 ns setup, +0.020 ns hold |
| [Routing](fpga/route.rpt) and [DRC](fpga/drc.rpt) | 10,918/10,918 routable nets, zero errors and zero violations |
| [Utilization](fpga/utilization.rpt) | 7,375 LUTs and 4,600 flip-flops including the diagnostic shell |
| [KV260 revB](fpga/board.log) | 512 matching seeds, 32,768 completed reads, 169,677 cycles including the final done sample for each seed |

The [hardware probe](fpga/probe.sv) exercises 32 planes with two page buffers each. It invalidates a prior tag, cancels a deliberately incorrect question, then issues the correct question. Every first fill reports a modeled failure. The probe checks that the directory retries once at the next level and stops on success. It checks payloads during grant stalls and the final level and status fields. The [Linux reader](fpga/test_directory.c) compares the full result and cycle count for each seed against the matching Verilator and XSim results. The board returned to `k26-starter-kits`, the boot session stayed unchanged and the temporary firmware package was removed.

The latest board test directly covers scenarios in [need/retry](../../wiki/trace/V-hbf-retry.md) and [nand/N29](../../wiki/trace/V-nand-N29.md). It provides component evidence for [NAND-BW-02](../../wiki/trace/V-NAND-BW-02.md) and [need/read_status](../../wiki/trace/V-hbf-read_status.md). Physical NAND voltage, payload integrity, complete host response encoding, terminal failure and link interoperability still need separate evidence. The probe generates flash responses in logic. The [FPGA matrix](../../wiki/FPGA.md) separates this run from earlier board probes.

## Simulation

Google Cloud XSim ran the three RTL variants in eight groups of 64 seeds per variant. All 24 groups matched the [local Verilator results](sim/verilator.log). Each replay includes 32,768 cancellations, 32,768 invalidations, 32,768 retries, 65,536 fills, 8,312 simultaneous invalidation and fill cycles and 45,785 stalled transfer cycles. The transfer queue supplied 30,701 grants and 34,835 bypassed it. The monitor counted 169,165 active cycles before the final done samples. The hardware reports 512 more cycles because it includes those samples.

[Predecode only](sim/xsim_predecode.log) · [Fill only](sim/xsim_fill.log) · [Combined](sim/xsim.log) · [Comparison bench](fpga/compare_tb.sv)

Two isolated bad copies challenged the comparator. XSim detected [ignored cancellations](sim/negative_cancel.log) at 110 ns and [the wrong retry increment](sim/negative_retry.log) at 550 ns. These intentional failures are separate from the passing RTL. The [128-plane regression](sim/read.log) passed 120/120 tests using the RTL BCH decoder with seeds 5–8. The [idle latency suite](sim/hbf_read_latency.json) uses a 1 ns RTL clock. It excludes modeled array sense time.

## Physical design

The SS layout and FF analysis of each design use the same routed database, extracted parasitics and the [previous constraints](../2026-12-30-directory/README.md#physical-design). The 900 ps period, I/O budgets and clock uncertainties remain unchanged. Each layout uses four OpenROAD threads. Synthesis used the local Yosys and slang flow. Google Cloud ran XSim, Vivado and OpenROAD on a 32-vCPU C2D VM. [Aggregate CPU counters](cloud/cpu.csv) show 86.9% busy time in one 30-second sample during parallel work.

The selected layout is [local_both SS](asap7/local_both/ss/route.log) and [FF](asap7/local_both/ff/route.log). It combines the two RTL changes with timing-driven placement and a targeted post-CTS repair. The repair split four nets across 22 buffers and added 43 hold buffers. Compared with the previous selected one-hot layout, the worst setup slack improved by 93.563 ps at SS and 30.685 ps at FF. The remaining worst paths start at [np_idle in SS](asap7/local_both/ss/setup.rpt) and [np_data in FF](asap7/local_both/ff/setup.rpt). Review plane arbitration and input fanout before adding latency to the read path.

## Comparing the routes

All 12 layouts finished detailed routing with zero route violations. All missed the original setup target. We selected the layout with the best worst-corner setup slack among the designs with clean routing, clean electrical checks and nonnegative hold in both corners. The earlier RTL with timing-driven placement had the best SS setup slack overall but missed FF hold by 7.883 ps. The chosen repair reduced total negative setup slack from −1,022,018.188 to −858,046.250 ps in SS and from −133,406.609 to −64,044.562 ps in FF relative to the previous selected route. Cell area increased from 3,529 to 3,778 µm².

| Layout | Logs | Setup SS / FF (ps) | Hold SS / FF (ps) | Electrical SS / FF | Area (µm²) | First passing sample (ps) | Gate seeds |
|---|---|---:|---:|---:|---:|---:|---:|
| Predecode | [SS](asap7/predecode/ss/route.log) / [FF](asap7/predecode/ff/route.log) | -657.547 / -200.646 | +39.766 / +3.551 | 41 / 20 | 3607 | [2675](asap7/predecode/period.jsonl) | [512](sim/predecode_gate.log) |
| Fill | [SS](asap7/fill/ss/route.log) / [FF](asap7/fill/ff/route.log) | -778.625 / -167.220 | +27.756 / +3.314 | 51 / 36 | 3530 | [2775](asap7/fill/period.jsonl) | [512](sim/fill_gate.log) |
| Combined | [SS](asap7/both/ss/route.log) / [FF](asap7/both/ff/route.log) | -675.348 / -210.441 | +36.505 / +3.387 | 52 / 26 | 3624 | [2700](asap7/both/period.jsonl) | [512](sim/both_gate.log) |
| Combined, timing driven | [SS](asap7/both_timing/ss/route.log) / [FF](asap7/both_timing/ff/route.log) | -583.077 / -162.217 | +28.580 / -7.139 | 35 / 21 | 3771 | [Hold open](asap7/both_timing/period.jsonl) | [512](sim/both_timing_gate.log) |
| Combined, smaller CTS clusters | [SS](asap7/both_cluster/ss/route.log) / [FF](asap7/both_cluster/ff/route.log) | -632.334 / -163.591 | +39.501 / +8.438 | 8 / 0 | 3566 | [2625](asap7/both_cluster/period.jsonl) | [512](sim/both_cluster_gate.log) |
| Fill, timing driven | [SS](asap7/fill_timing/ss/route.log) / [FF](asap7/fill_timing/ff/route.log) | -617.032 / -136.938 | +29.103 / -0.182 | 0 / 0 | 3727 | [Hold open](asap7/fill_timing/period.jsonl) | [512](sim/fill_timing_gate.log) |
| Predecode, timing driven | [SS](asap7/pre_timing/ss/route.log) / [FF](asap7/pre_timing/ff/route.log) | -656.220 / -185.765 | +23.941 / +6.486 | 3 / 0 | 3729 | [2650](asap7/pre_timing/period.jsonl) | [512](sim/pre_timing_gate.log) |
| Earlier RTL, timing driven | [SS](asap7/onehot_timing/ss/route.log) / [FF](asap7/onehot_timing/ff/route.log) | -575.952 / -134.080 | +12.196 / -7.883 | 21 / 19 | 3670 | [Hold open](asap7/onehot_timing/period.jsonl) | [512](sim/onehot_timing_gate.log) |
| Clustered with slew repair | [SS](asap7/local_cluster/ss/route.log) / [FF](asap7/local_cluster/ff/route.log) | -626.514 / -162.681 | +25.676 / +6.225 | 5 / 0 | 3566 | [2625](asap7/local_cluster/period.jsonl) | [512](sim/local_cluster_gate.log) |
| Fill with hold repair | [SS](asap7/local_fill/ss/route.log) / [FF](asap7/local_fill/ff/route.log) | -631.293 / -154.943 | +39.249 / +8.962 | 0 / 0 | 3730 | [2575](asap7/local_fill/period.jsonl) | [512](sim/local_fill_gate.log) |
| **Combined with both repairs** | [SS](asap7/local_both/ss/route.log) / [FF](asap7/local_both/ff/route.log) | -618.850 / -158.997 | +48.708 / +14.454 | 0 / 0 | 3778 | [2550](asap7/local_both/period.jsonl) | [512](sim/local_both_gate.log) |
| Predecode with slew repair | [SS](asap7/local_pre/ss/route.log) / [FF](asap7/local_pre/ff/route.log) | -655.686 / -186.222 | +28.232 / +7.143 | 5 / 0 | 3729 | [2650](asap7/local_pre/period.jsonl) | [512](sim/local_pre_gate.log) |

The [period sweep](cloud/period.py) reloads the fixed layout and its SPEF, verifies the original 900 ps numbers and then re-applies the same constraints at diagnostic periods. The fractional I/O allowances scale with the period. Each JSON row records setup slack, hold slack and total negative setup slack in picoseconds for each corner. The last two 25 ps samples bracketing the crossing on the selected layout are [2,525 ps and 2,550 ps](asap7/local_both/period.jsonl). Worst setup slack moves from −1.350 to +8.150 ps. The bracket describes this layout and budget model only. A remaining hold violation at 4,000 ps stops the search for that route. Electrical checks stay separate from the diagnostic timing samples.

## Post-route checks

Icarus on Google Cloud compared each routed netlist with all 512 XSim vectors. Each of the 12 layouts produced the same 512 result words and 169,677 cycles as the physical probe. No SDF delays are applied. These are functional checks and do not demonstrate silicon timing. The repeated vectors add no extra independent stimulus coverage.

Some timing-driven placements use an additional DFFHQNx2 cell. An initial elaboration failed for four layouts because the functional library lacked that drive strength. The [model builder](cloud/prepare_gate.py) checks the clock and next-state declarations against Liberty for each drive strength and handles the asynchronous flip-flop's inverted output. The four runs were rebuilt and replayed. No routed netlist was modified to address the simulation issue.

## Reproduction

1. Start with the [previously patched checkout](../2026-12-30-directory/README.md#reproduce). Preserve the previous one-hot directory and read plane as the two reference modules. Apply [changes.patch](changes.patch) to the checkout. The predecode variant uses only the new directory, the fill variant only the new plane. Both changes are in the hardware build.
2. Use [prepare.sh](cloud/prepare.sh) to stage the sources and compile the mapped netlists. Run in a fresh directory with the tool paths and ASAP7 kit supplied by the caller. Set `DESIGN`, `ASAP7` and `SLANG` to absolute paths, then run `bash cloud/prepare.sh /path/to/new-worker` from this report directory. Yosys 0.64 and the slang plugin must match the original toolchain. The script checks the mapped netlists before deployment. It does not start or resize a VM. Compare staged [input hashes](cloud/INPUTS.sha256). Each raw implementation manifest covers pre-sanitization reports and binary outputs. Published files have independent [SHA-256 hashes](SHA256SUMS).
3. On the Linux worker set absolute OPENROAD, BOARD_REPO and VIVADO_SETTINGS paths. Run `bash replay_all.sh` from the staged directory. [The driver](cloud/replay_all.sh) runs [the matrix](cloud/matrix.sh) for XSim, Vivado and six routes, then adds the predecode and one-hot timing variants. The [four repairs](cloud/repairs/launch.sh) reuse their parent post-CTS databases. To replay only the functional gate checks, use [parallel.sh](cloud/parallel.sh). The [negative controls](cloud/negative.sh) operate on isolated copies.
4. For a KV260 test, copy the [stress packaging script](fpga/package.sh) and [reader](fpga/test_directory.c) to fpga/kv260/directory/stress in the patched checkout. Use the actual Vivado out directory, [XSim](sim/xsim.log) and [Verilator](sim/verilator.log) logs as arguments. Verify the [bitstream hash](fpga/MANIFEST) before loading firmware. The existing guarded board script checks the idle starter image and restores it on exit. No board credentials are required for simulation, P&R or offline report review.
