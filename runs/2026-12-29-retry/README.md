# A host retry after a page rewrite

**29 December 2026** · [All 28 original blockers](../../wiki/retests.md) · [Architecture paths](../../wiki/architecture.csv) · [Design patch](design.patch) · [Evidence hashes](SHA256SUMS)

The original RTL returned an uncorrectable read error on one of 64 transfers from a healthy replacement page. The repaired read plane recognized the stale retry and returned the replacement bytes on all 64 transfers. The KV260 exercised the decision logic. The full read directory still misses the 900 ps timing target in OpenROAD.

## Retry

[ARD-03](../../wiki/trace/ARD-03.md) → [SOC-03](../../wiki/trace/SOC-03.md) → [SS-ECC](../../wiki/trace/SS-ECC.md) → [nand/N30](../../wiki/trace/IP-nand-N30.md) → [Verification](../../wiki/trace/V-nand-N30.md) → [Physical design](../../wiki/trace/PNR-hbf_rd_dir.md)

The old copy needed retry level 3. The replacement needed level 1. A write completed after the old copy failed levels 0 and 1. The host then sent level 2, which could skip the only working level on the new copy.

In [the focused change](host-retry.patch), `hbf_rd_plane` remembers invalidation in two bits, one per resident tag. A later host retry that matches a failed, invalidated row starts a fresh sense at level 0. When that sense calls for a retry, the next requested level is 1. A different row keeps its requested level. A fresh read or tag replacement clears the marker.

| Test | Before | After |
|---|---|---|
| `host_repeats` | One `0x4` and 63 OK beats at the end | The requested levels 0, 1, 2, 1 returned RETRY(1), RETRY(2), RETRY(1), then 64 OK beats. The block and SMART loss counts stayed at zero. |
| `host_new_data` | Wrong status and data | All 64 beats of 512 bits matched the inverted payload. No stale beat or false loss. |
| Other read and move cases | Separate historical results | All nine move tests passed with seed 1. The two rewrite cases also passed on seeds 2, 3 and 4. Nine channel regression tests passed. |

[Before log](sim/red_same.log) · [After log](sim/move_final.log) · [Additional seeds](sim/host_sweep.log) · [Channel regressions](sim/channel.log)

The first sweep exposed a simulation startup problem. The NAND model could sample random signals as commands at time zero. The bench now keeps it in reset until the initial power sequence starts. Both sides of the directed comparison used that same bench. The earlier nine channel tests used the repaired RTL before the bench change. The run summaries retain the source IDs.

**Firmware rule for this prototype** · Serialize writes to the same page during a host retry. If a write completes, drop the outstanding retry level and restart at level 0. Save RDCFG, the page address, mapping generation, last response and loss counters. A reset or eviction can discard the marker. Concurrent clients need a generation contract before we can rely on this behavior across arbitrary command sequences. This is a project rule for [NAND-ECC-03](../../wiki/trace/IP-NAND-ECC-03.md).

## Startup

The link test exercised each configuration with two channels, 16 seeds and 64 starts per seed. It included power-up and BUCR resets. The test counts an arrival in the same cycle as Active in its first bucket.

| RTL configuration | Completed starts | Base die at or before Active / later | NPU at or before Active / later |
|---|---:|---:|---:|
| [npu](sim/npu/hbf_die_starts.json) | 1,024 | 355 / 669 | 668 / 356 |
| [stack](sim/stack/hbf_die_starts.json) | 1,024 | 303 / 721 | 720 / 304 |

A second test held the host link down for 100, 500, 1,500 and 3,000 ns after BUCR 01 on each channel. Each configuration completed eight pending reads exactly once. No early acceptance, lost response, refusal or outstanding request was observed. The traffic generator queues demand and waits for local readiness before asserting ARVALID. An independently driven request during training remains open. [NPU log](sim/early_npu.log) · [Stack log](sim/early_stack.log)

[Seven control tests](sim/func.log) covered power, READY, missing steps, link errors and BUCR with commands in flight. In the [reduced integration test](sim/whole2.log), two channel RTL instances reached READY 144,400 ns after the links started. They wrote 141 and 96 pages and read 276 and 256 pages. The test used modeled NAND and PHY behavior. It does not establish compliance with an independent UCIe partner, a real flash part or a 16-channel package.

## KV260

Google Cloud ran Vivado 2022.2 for the K26 diagnostic at 100 MHz. [XSim](fpga/verify.log) passed four invalidation cases. [Implementation](fpga/route.rpt) routed all 4,222 routable nets with zero routing errors. [DRC](fpga/drc.rpt) found zero violations. [Timing](fpga/timing.rpt) showed +5.469 ns setup slack and +0.020 ns hold slack. [Utilization](fpga/utilization.rpt) was 1,765 LUTs and 2,231 flip-flops.

The [physical board log](fpga/board.log) records 1,008 CRC basis vectors, two additional patterns, 765 headers, 16 read outcomes and four host invalidation cases. The probe drives the read-plane logic with synthetic sense outcomes. Payload checking ran in simulation. The original starter image was restored and the boot session was unchanged. [Verilator probe](fpga/verilator.log) · [Original build hashes](fpga/MANIFEST)

## Physical design

Google Cloud ran [OpenROAD 26Q4-5064-g53b84b1bfd](https://github.com/The-OpenROAD-Project/OpenROAD/releases/tag/26Q4-5064-g53b84b1bfd) on four threads. We used [ASAP7 RVT](https://github.com/The-OpenROAD-Project/OpenROAD/tree/533abfc8da88795cbc3f461c80d770903029a9e9/test/asap7), a 900 ps period, 25 ps setup uncertainty, 10 ps hold uncertainty, 5 fF output load and 180 ps default I/O budgets. The directory also uses `flow/hbf_rd_dir.sdc`. Pins are placed automatically. The plane core spans 19 × 19 µm. The 32-plane directory uses a 92 × 92 µm core with PL_LG=7, NP_Q=0 and LAT_Q=0.

We placed cells, built the clock tree, repaired timing and routed at SS (0.63 V, 100 °C). OpenRCX extracted parasitics and the timing tool read the SPEF back. We reopened the same routed database with FF libraries (0.77 V, 0 °C) and repeated extraction and timing. Each pair shares its route violation count. This is a block experiment with a predictive technology kit. Production pin constraints, foundry signoff, LVS, package extraction and a final GDS remain outside these results.

| Block and report | Setup slack (ps) | Hold slack (ps) | Route violations | Electrical violations |
|---|---:|---:|---:|---:|
| [Read plane SS](asap7/plane_16_ss/route.log) | +41.119 | +21.156 | 0 | 0 |
| [Read plane FF](asap7/plane_16_ff/route.log) | +287.715 | +6.744 | 0 | 0 |
| [Directory SS](asap7/directory_pre/route.log) | −822.380 | +34.408 | 0 | [9](asap7/directory_pre/electrical.rpt) |
| [Directory FF](asap7/directory_pre_ff/route.log) | −274.799 | +7.259 | 0 | [6](asap7/directory_pre_ff/electrical.rpt) |

The [unmodified plane](asap7/plane_before/route.log) had +3.934 ps setup, +2.639 ps hold and one electrical violation at SS. The [repaired plane with no hold margin](asap7/plane_after/route.log) missed hold by 0.096 ps. We tried 12, 16, 20, 25 and 40 ps hold margins. The 16 ps setting maximized the smallest setup or hold slack across the two corners. The clock period stayed fixed. [All 16 corner records](../../data/physical_trials.json)

The directory's [first route](asap7/directory_initial.log) had [−1,343.512 ps extracted SS setup slack](asap7/directory_rcx/route.log). Port buffering, earlier design repair and hold repair reduced the shortfall by 521.132 ps. The [worst SS path](asap7/directory_pre/setup.rpt) ends at `xf_row[8]`. Inspect the row selection logic, fanout to `xf_row` and `sn_row`, and [slew failures](asap7/directory_pre/electrical.rpt) before the next route. Recheck interface latency if adding a pipeline stage. The [fast corner](asap7/directory_pre_ff/setup.rpt) still misses setup. The directory remains open.

A separate local run of the published script used OpenROAD `533abfc8da88795cbc3f461c80d770903029a9e9`. The plane again had zero route and electrical violations. [SS](local-replay/ss/route.log) returned +43.147 ps setup and +18.210 ps hold. [FF](local-replay/ff/route.log) returned +286.748 ps setup and +7.101 ps hold. A duplicate local directory route was stopped after the remote run completed. Only the completed cloud directory route contributes to the table.

## Reproduce the tests

Use a fresh checkout of [the design base](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/tree/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2). Set `RUN` to the absolute path of this report directory. [design.patch](design.patch) includes the prerequisite working changes and test fixtures. [host-retry.patch](host-retry.patch) isolates the change to the read plane. Apply the full patch once. [inputs.json](inputs.json) holds the base revision and 20 file hashes.

```sh
git apply --check "$RUN/design.patch"
git apply "$RUN/design.patch"
python3 - "$RUN/inputs.json" <<'PY'
import hashlib, json, pathlib, sys
for name, expected in json.load(open(sys.argv[1]))["files"].items():
    assert hashlib.sha256(pathlib.Path(name).read_bytes()).hexdigest() == expected, name
PY
export CXXFLAGS=-std=c++20
python tb/hbf_top/run.py move PL_LG=4 BLK_LG=4 LB_W=2 STAGES=4
SEED=2-4 CASE='host_(repeats|new_data)$' python tb/hbf_top/run.py move PL_LG=4 BLK_LG=4 LB_W=2 STAGES=4
CASE='(first_start|warm_resets|reset_before_ready|link_lost|read_codes|lost_pages|all_fail|stop_and_start|read_among_rewrites)$' python tb/hbf_top/run.py top PL_LG=4 BLK_LG=4 LB_W=2 STAGES=4
for mode in npu stack; do
    TESTCASE=test_link_start SEED=1-16 python tb/hbf_die/run.py "$mode" NCH=2
    MODULE=test_pending_start TESTCASE=pending_read python tb/hbf_die/run.py "$mode" NCH=2
done
python tb/hbf_die/run.py func NCH=3
python tb/hbf_die/run.py whole NCH=2 PL_LG=4 BLK_LG=4 LB_W=2 SPARES=2 AREA_LG=10 BOOT_LIMIT=200000 STAGES=4
make -C fpga/kv260 stage
# Optional CRC reference check requires the authorized attachment in sources/
make -C fpga/kv260 sim
```

The CRC reference bench reads `sources/crc_gen.vs` from the UCIe 3.0 PDF attachment. Its SHA-256 is `046c635ed251018bf842979f0b377bd4f49ea433e97c336ebc8d47f0a18e01c4`. It is not distributed here. The board build does not depend on this attachment.

Simulation used Python 3.12, cocotb 2.1.0 and Verilator 5.054. To reproduce the failing comparison in a separate patched checkout, reverse only `host-retry.patch` with `git apply -R` and run the two host cases at seed 1. For the K26 implementation pass the absolute staging, board repository and output paths to `fpga/kv260/build.tcl` with Vivado in batch mode. The target is `xck26-sfvc784-2LV-c`.

For [the physical flow](asap7/run.sh), set `DESIGN` to the patched checkout, `ASAP7` to OpenROAD's `test/asap7` and `SLANG` to the Yosys slang plugin. Use absolute paths. Run the following from a new directory with Yosys 0.64 and OpenROAD on the executable path.

```sh
export DESIGN ASAP7 SLANG
mkdir plane directory
(cd plane && bash "$RUN/asap7/run.sh" hbf_rd_plane 16)
(cd directory && bash "$RUN/asap7/run.sh" hbf_rd_dir 20)
```

Reapplying the patch and re-synthesizing reproduced both [mapped netlist hashes](asap7/original-inputs.sha256). The [layout manifest](asap7/local-layouts.sha256) identifies the locally archived ODB, DEF, Verilog and SPEF. The distributed reports omit machine paths and normalize whitespace. The [simulation folder](sim/) includes runner JSON and selected log lines. The FPGA build manifest records the original files before normalization. Use [SHA256SUMS](SHA256SUMS) to verify the published files.
