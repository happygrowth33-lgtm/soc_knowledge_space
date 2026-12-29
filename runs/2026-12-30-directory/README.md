# Read directory verification and physical design

**30 December 2026** · [Host rewrite](../../wiki/trace/IP-nand-N30.md) · [Read retry](../../wiki/trace/IP-hbf-retry.md) · [Compare timing](../../wiki/trace/PNR-hbf_rd_dir.md) · [RTL change](directory.patch) · [Hashes](SHA256SUMS)

**The directory passed the functional checks. It still misses the 900 ps ASIC setup target at both corners.** The FPGA ran a 32-plane directory at 100 MHz with synthetic flash responses. The 128-plane RTL regression ran separately. Neither result establishes physical NAND, HBF or UCIe interoperability.

## What changed

In the [previous layout](../2026-12-29-retry/README.md#physical-design), selecting a row from 64 page buffers left `xf_row[8]` 822.380 ps late at the slow corner. The revised directory registers a one-hot grant alongside each check, sense and transfer tag. It masks and combines each column of row or stage bits in parallel. On a stall the grant must stay stable. A queued transfer takes priority over an immediate grant. The change preserves the interface and pipeline depth.

## Simulation

The [comparison bench](fpga/compare_tb.sv) drives the old and revised directories with identical inputs. It checks the grants, valid row and retry payloads, lookup result, per-plane state and read status every active cycle. Each seed exercises both page buffers of all 32 planes. The same 64 seeds replay on the board and three routed netlists. Count the 4,096 transfers once when assessing coverage.

| Test | What had to pass | Recorded outcome |
|---|---|---|
| [Google Cloud XSim](sim/xsim.log) and [local Verilator](sim/verilator.log) | No divergence, all transfers complete, all 64 status words match | 4,096 transfers across 12,418 compared cycles in each simulator |
| [Fault injection](sim/negative.log) | Detect an intentionally wrong FIFO priority in a temporary copy | Comparator stopped on `XF diverged` at 470 ns |
| [Read path](sim/read.log) | 30 tests per seed, seeds 1–4, 128 planes and RTL BCH decoding | 120/120 passed |
| [Page moves](sim/move.log) | Verify page contents and check for stale or lost beats during a move | 9/9 passed, including 64 changed beats |
| [Channel](sim/channel.log) | Reset, lost links, failed pages and concurrent rewrites | 9/9 passed at reduced channel size |
| [Idle read latency](sim/hbf_read_latency.json) | Cold 4 KiB final beat below 150 ns after excluding the modeled 2,000 ns sense time | 149 ns, 24 samples per case, 1 ns RTL clock |

The transfer count includes 1,984 queued and 2,112 bypassed requests. The consumer stalled for 3,966 cycles. The simulator comparison counts active cycles before the final done sample of each seed. Including those 64 samples gives 12,482 cycles in the hardware status words. Moving the reset stimulus off the sampling edge aligned the two simulators. The latency test measures unloaded protocol overhead and does not account for routed delay.

A separate [reset problem](sim/reset.log) appeared in the read-path sweep. Seed 2 reached the row assertion at 1 ns before a falling reset edge had initialized the directory. The [testbench fix](reset.patch) drives a high-to-low reset transition before starting the clock. The assertion and synthesizable reset logic are unchanged. The final [results](sim/hbf_read_tests.json) include the full four-seed rerun. The [first run](sim/initial_read.log) overlaps seed 1.

## FPGA and board

Vivado 2022.2 on Google Cloud routed [9,493 of 9,493 nets](fpga/route.rpt) with [zero DRC violations](fpga/drc.rpt). The [timing report](fpga/timing.rpt) shows +4.100 ns setup and +0.021 ns hold slack at 100 MHz. The [implementation](fpga/utilization.rpt) used 6,404 LUTs and 4,207 flip-flops.

On a [physical KV260 revB](fpga/board.log), the [driver](fpga/test_directory.c) compared each complete status word, including completion count and elapsed cycles, against the simulator vectors. All 64 matched. The board returned to `k26-starter-kits` in the same boot session and the test package was removed. The FPGA exercises the [directory probe](fpga/probe.sv). Flash completion and stalls are generated inside the probe. It does not exercise the external PHY or a complete memory stack.

## Physical design

Google Cloud ran OpenROAD 26Q4-5064-g53b84b1bfd with four threads. Each SS layout has a 92 × 92 µm core and a second analysis of the same routed database with FF libraries. OpenRCX extracted parasitics and OpenSTA read back the SPEF. All rows use the same directory SDC, 900 ps period, 25 ps setup uncertainty and 10 ps hold uncertainty. ASAP7 RVT corners are SS at 0.63 V and 100 °C, and FF at 0.77 V and 0 °C. Each new layout finished detailed routing with zero routing violations.

| Layout | Setup slack SS / FF (ps) | Hold slack SS / FF (ps) | Slew violations SS / FF | Cell area (µm²) | SS total negative slack (ps) |
|---|---:|---:|---:|---:|---:|
| Previous [SS](../2026-12-29-retry/asap7/directory_pre/route.log) / [FF](../2026-12-29-retry/asap7/directory_pre_ff/route.log) | −822.380 / −274.799 | +34.408 / +7.259 | 9 / 6 | 3,564 | −959,079.250 |
| One-hot [SS](asap7/onehot_ss/route.log) / [FF](asap7/onehot_ff/route.log) | −710.891 / −224.157 | +19.874 / +8.659 | 129 / 114 | 3,524 | −1,022,223.062 |
| Global repair [SS](asap7/eco_ss/route.log) / [FF](asap7/eco_ff/route.log) | −1,232.029 / −418.368 | +42.431 / +6.895 | 1 / 0 | 3,969 | −1,835,172.500 |
| **Targeted repair** [SS](asap7/focus_ss/route.log) / [FF](asap7/focus_ff/route.log) | **−712.413 / −189.682** | **+32.840 / +8.127** | **18 / 14** | **3,529** | **−1,022,018.188** |

The [global repair](asap7/repair.tcl) applied a fanout target of 16 and a 36 µm wire limit after clock tree synthesis. This reduced slew violations but increased area and delay. The [targeted repair](asap7/focus.tcl) added 47 buffers to 13 nets identified from the original one-hot slew reports. It cost 1.522 ps of SS setup slack against the first one-hot route and improved FF slack by 34.475 ps. The database selects this layout as the starting point for the next experiment.

Against the previous RTL, worst setup slack improved by 109.967 ps at SS and 85.117 ps at FF. Total negative slack worsened at both corners and the [SS](asap7/focus_ss/electrical.rpt) and [FF](asap7/focus_ff/electrical.rpt) slew counts are higher. The counts cover final slew and capacitance checks. The additional fanout target belongs to the global repair step. Routing completion alone does not close timing.

**Next check.** Inspect the [SS invalidation path](asap7/focus_ss/setup.rpt) from `lr_void[3]` and the [FF fill path](asap7/focus_ff/setup.rpt) from `fe_b[0]`. Check simultaneous invalidation, fill and transfer stalls before changing arbitration or adding latency. Require nonnegative setup and hold, zero electrical violations and a clean detailed route at the original constraints. The read plane has its own [earlier timing evidence](../2026-12-29-retry/README.md#physical-design). This standalone directory experiment does not establish full-chip timing, LVS or production signoff.

## Post-route functional checks

Icarus Verilog replayed the 64 XSim vectors on the [one-hot](sim/onehot_gate.log), [global repair](sim/eco_gate.log) and [targeted repair](sim/focus_gate.log) routed netlists. Each matched all 64 words and 12,482 cycles. The replay has **zero delay** and uses no SDF. The [checker](fpga/gate_check.py) uses Yosys for combinational functions and checks the two flip-flop models against Liberty. A generated asynchronous flip-flop model held QN high in normal operation, so the simulator uses explicit next-state, clear and preset behavior for these two cell types. The mapped netlists and timing libraries are unchanged.

## Reproduce

Use [design revision 6dd5fda](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/tree/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2). Set `RUN` to the absolute path of this report's folder and work from the clean design checkout. The [prerequisite patch](../2026-12-29-retry/design.patch) supplies the revised plane and KV260 shell. The staging script reads the old directory with `git show`. The staged files must match [all ten source hashes](sim/sources.sha256).

```sh
git apply "$RUN/../2026-12-29-retry/design.patch"
git apply "$RUN/directory.patch" "$RUN/reset.patch"
mkdir -p fpga/kv260/directory
cp "$RUN"/fpga/*.{sv,c,sh,py} fpga/kv260/directory/
bash fpga/kv260/directory/stage.sh "$PWD/build/dir-stage"
(cd build/dir-stage && shasum -a 256 -c "$RUN/sim/sources.sha256")
python3 "$RUN/sim/check_negative.py" build/dir-stage
SEED=1-4 python tb/hbf/run.py read PL_LG=7
python tb/hbf/run.py latency PL_LG=7
python tb/hbf_top/run.py move PL_LG=4 BLK_LG=4 LB_W=2 STAGES=4
CASE='(first_start|warm_resets|reset_before_ready|link_lost|read_codes|lost_pages|all_fail|stop_and_start|read_among_rewrites)$' python tb/hbf_top/run.py top PL_LG=4 BLK_LG=4 LB_W=2 STAGES=4
```

With Vivado on PATH, run `(cd build/dir-stage && bash "$RUN/fpga/run.sh")`. Export `BOARD_REPO` pointing to the K26 board definitions to include implementation. [Packaging](fpga/package.sh) checks the matching simulator logs before generating a board package. The scripts above do not reconfigure a board.

For ASIC reproduction, set `DESIGN` to the patched checkout, `SLANG` to the Yosys plugin and `ASAP7` to OpenROAD's `test/asap7` directory. Use absolute paths. Run `bash "$RUN/asap7/replay.sh" "$PWD/build/directory-routes"` with a new output folder. The [script](asap7/replay.sh) uses the [original flow](../2026-12-29-retry/asap7/place_route.tcl), restarts both repairs from the same CTS checkpoint, recalculates [spatial groups](asap7/make_focus.py) and replays the routed netlists. Compare the [mapped inputs](asap7/inputs.sha256) and [layout hashes](asap7/local-layouts.sha256) when reviewing differences.

[SHA256SUMS](SHA256SUMS) covers the published files. Logs are trimmed or have local paths removed. The [build manifest](fpga/MANIFEST) identifies raw outputs from implementation, including the initial simulation. The [checkpoint hashes](fpga/raw-checkpoints.sha256) include the final off-edge simulation log as `xsim2.log`. Binary FPGA images, checkpoints and full routed databases remain outside Git.
