# A different read plane changed the retry result

[Follow-up simulation](RetryIsolation.md) isolated the host retry logic and verified a small patch against the recorded status words. The board result below still describes the synchronized RTL.

**KV-017 failed the N30 component check on 192 of 512 seeds.** The board reproduced all 512 responses predicted for the synchronized RTL. The [job receipt](evidence/eco11/kv260.json) records this distinction in two fields. `state=pass` means evidence collection and firmware restoration succeeded. `design_state=failed` is the result recorded for KV-017 in the engineering database.

[ARD-03](trace/ARD-03.md) → [SOC-03](trace/SOC-03.md) → [SS-ECC](trace/SS-ECC.md) → [nand/N30](trace/IP-nand-N30.md) and [need/retry](trace/IP-hbf-retry.md)

## Why we ran placement and routing again

The [KV-016 checkout](evidence/eco10/worktree.json) included logic that remembered the failed row after invalidation. The [synchronized commit](evidence/eco10/sdd.json) `adbdae87028454664a39f33ec55fdc32b1b54b9e` lacked that logic. Its [read plane](../engineering/gds/eco11/hbf_rd_plane.sv) copies the host's requested level into the newly allocated slot. The two builds used the same HBF package, [on-chip checker](../engineering/gds/eco11/probe.sv) and host stimulus. The changed plane required a separate FPGA bitstream and timing report.

| Measure | [KV-016](RetryECO10.md) | [KV-017](evidence/eco11/fpga.json) |
|---|---:|---:|
| Read plane SHA-256 prefix | `eba27e4db06a` | `9fe5989e685a` |
| 100 MHz setup slack | +6.684 ns | +6.529 ns |
| Hold slack | +0.017 ns | +0.019 ns |
| CLB LUTs | 940 | 936 |
| CLB registers | 1,259 | 1,255 |
| Routing errors and DRC violations | 0 | 0 |
| Host retry mismatches | 0 | **192** |

The timing results cover each complete KV260 image. They carry no ASIC timing or GDS signoff credit.

## What failed

Each case runs 64 seeds. A and B occupy the two slots, with B the younger page. The host requests B again after the invalidation. The [original case definitions](RetryECO10.md#eight-cases-on-one-plane) describe all eight scenarios.

| Case | Action before retrying B | Mismatches |
|---|---|---:|
| 0 | Invalidate the block containing A and B | 64 / 64 |
| 1 | Invalidate that block and load C into the older slot | 64 / 64 |
| 3 | Invalidate only B | 64 / 64 |
| 2 | Replace both slots after block invalidation | 0 / 64 |
| 4 and 5 | Invalidate A or a different block | 0 / 128 |
| 6 and 7 | Invalidate after success or request the same level | 0 / 128 |

Seed `15a3` illustrates the defect. B first failed at level 1. After B was invalidated the host requested level 2. At clock 56 the original plane sensed row `15a3` at level 0 and the synchronized plane sensed the same row at level 2. The [KV-016 result](evidence/eco10/board.log) was `802051e2`. [KV-017](evidence/eco11/board.log) returned `812051e0`. Bit 24 flags the wrong sense response. The low signature bits reflect the level change.

**Firmware guidance for this revision** — after a write invalidates a failed row, discard the stale retry level and issue a fresh request at level zero. Carry the page or erase-block identity across queued commands. The synchronized plane cannot recover the original level on behalf of the host.

## How to audit the result

The original [KV-016 testbench](../engineering/gds/eco10/check.sv) stopped at the first mismatch on the synchronized plane. A passive Verilator monitor recorded each of 1,728 sense requests per version. The archived traces `probe/replay/prior/senses.log` and `probe/replay/sync/senses.log` identify the exact cycles, rows and levels. The board reports a folded signature and fault flags for each seed.

The [KV-017 testbench](../engineering/gds/eco11/check.sv) checks for the exact defect pattern. The [XSim trace](evidence/eco11/xsim.log), Verilator, an independent Python model and the board agree. The [per-seed evidence](evidence/eco11/seeds.jsonl) includes both expected and observed words and the SHA-256 of each corresponding log line, including its newline. The [board log](evidence/eco11/board.log) confirms restoration of `k26-starter-kits`, unchanged boot files and removal of the temporary image.

To close the defect, rerun the original zero-fault test on the corrected revision. Require all eight cases to pass, then check [end-to-end data integrity](trace/V-nand-N30.md) under concurrent writes and [device retry behavior](trace/V-hbf-retry.md). This component test uses modeled NAND responses and exercises host retry only.

[FPGA build](../engineering.html#build/kv260-sync) · [RTL version](../engineering.html#rtl/eco11-sync-probe) · [Private evidence archive](../engineering.html#archive/gds-eco11-fpga)
