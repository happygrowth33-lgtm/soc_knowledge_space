# Does the host retry patch fix the failed cases?

**Yes. [KV-018 passed all 512 seeds](evidence/eco12/kv260.json) on the KV260.** The patched image corrected the 192 responses that failed on KV-017 and preserved all 320 previously correct responses. This establishes the fix for the tested host retry cases on one plane.

The [synchronized read plane](RetryECO11.md) failed 192 seeds after a write invalidated a failed read. The [host retry patch](../engineering/gds/eco11/host/retry.patch) adds a flag for each of the two resident row tags. When a later retry arrives for an invalidated failed row, the plane starts at level zero. A fresh allocation consumes the old tag. The [patched RTL](../engineering/gds/eco11/host/hbf_rd_plane.sv) leaves the device retry and writer interlock logic of the synchronized version unchanged.

[ARD-03](trace/ARD-03.md) → [SOC-03](trace/SOC-03.md) → [SS-ECC](trace/SS-ECC.md) → [nand/N30](trace/IP-nand-N30.md) and [need/retry](trace/IP-hbf-retry.md)

## Why the FPGA was rebuilt

The read plane changed again. A fresh Vivado build binds the patched source to a new bitstream, place-and-route checkpoint and set of timing reports. All three trials use the [same on-chip checker](../engineering/gds/eco10/probe.sv), HBF package and eight directed cases. The host-only version isolates the effect of the [small RTL change](../engineering/gds/eco11/host/retry.patch).

| Measure | [KV-016](RetryECO10.md) | [KV-017](RetryECO11.md) | [KV-018](evidence/eco12/fpga.json) |
|---|---:|---:|---:|
| Read plane | Earlier working copy | Synchronized commit | Host retry patch |
| Read plane SHA-256 prefix | `eba27e4db06a` | `9fe5989e685a` | `29080b582932` |
| Setup slack at 100 MHz | +6.684 ns | +6.529 ns | +6.301 ns |
| Hold slack | +0.017 ns | +0.019 ns | +0.023 ns |
| CLB LUTs | 940 | 936 | 931 |
| CLB registers | 1,259 | 1,255 | 1,257 |
| DRC violations and routing errors | 0 | 0 | 0 |
| Board mismatches | 0 | 192 | **0** |

These numbers describe each complete diagnostic FPGA image. The [KV-018 report summary](evidence/eco12/fpga.json) records the SHA-256 of each source report. Vivado also emitted noncritical synthesis warnings. The private archive retains the complete build log at `fpga/cloud/vivado.log`.

## Which retry levels changed?

The earlier [isolation study](RetryIsolation.md) passed 30 read checks in simulation with this read plane. KV-018 used the same read plane, HBF package and probe source hashes. The [XSim trace](evidence/eco12/xsim.log), Verilator and a separate Python model produced the same 512 words as KV-016. The passive monitor recorded 1,728 sense requests across 32,768 clocks. Every cycle, row and retry level matched the KV-016 reference. The archive contains the monitor output at `fpga/observer/senses.log`.

| Case | Stimulus | Result relative to KV-017 |
|---|---|---:|
| 0 | Invalidate the block containing both failed rows | 64 restarts restored |
| 1 | Invalidate both rows and reuse the older slot | 64 restarts restored |
| 3 | Invalidate only the failed target page | 64 restarts restored |
| 2, 4, 5, 6, 7 | Eviction, unrelated invalidation, prior success or no advance | 320 responses preserved |

Seed `15a3` was the first failure on KV-017. The [per-seed comparison](evidence/eco12/seeds.jsonl) shows the status word changed from `812051e0` to `802051e2`. After the write invalidated the page, the plane restarted at level zero instead of using the requested level 2.

The [KV-018 board log](evidence/eco12/board.log) starts with the image SHA-256. It matches the [package manifest](../engineering/records/board/kv260-host.sha256). The log ends with a successful test, restoration of `k26-starter-kits` to operating state, unchanged boot files and removal of the temporary package.

## Firmware guidance

Track the page and erase block associated with a retry. After a conflicting write, start at level zero. The hardware can recognize the stale command while the failed tag remains resident. Once both slots have been replaced, firmware must supply the correct starting level.

The probe exercises one read plane with modeled responses. [End-to-end N30 verification](trace/V-nand-N30.md) still requires data-version checks under concurrent reads, writes and eviction. [Device retry limits and final payloads](trace/V-hbf-retry.md) require separate evidence. FPGA timing gives no ASIC timing or full-chip signoff credit.

[FPGA build](../engineering.html#build/kv260-host) · [RTL version](../engineering.html#rtl/eco12-host-probe) · [Private archive](../engineering.html#archive/gds-eco12-fpga)
