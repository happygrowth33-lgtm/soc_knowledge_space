# Which read plane change fixes the retry failure?

[ARD-03](trace/ARD-03.md) → [SOC-03](trace/SOC-03.md) → [SS-ECC](trace/SS-ECC.md) → [nand/N30](trace/IP-nand-N30.md) and [need/retry](trace/IP-hbf-retry.md)

**The host retry change alone cleared both failures in simulation.** It passed the 30 read checks and reproduced all 512 status words recorded on KV-016. The change to internal retry alone retained the failure in the `anything` test and the same 192 differences from KV-016.

[Minimal patch](../engineering/gds/eco11/host/retry.patch) · [RTL](../engineering/gds/eco11/host/hbf_rd_plane.sv) · [Dashboard](../engineering.html#rtl/eco11-isolate-host) · [Archived files](../engineering.html#archive/gds-eco11-isolation) · [Traces and input hashes](evidence/eco11/isolation.json)

## One source file changed

The baseline is the [synchronized design](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/commit/adbdae87028454664a39f33ec55fdc32b1b54b9e). Each new run changed only `rtl/hbf/hbf_rd_plane.sv` among 22 read suite inputs. The directory, fill, crossbar and five testbench files were identical across runs. The local plane row substitutes the entire plane from the worktree while retaining those synchronized inputs.

| Read plane | RTL version | Passed out of 30 | Failed test | Simulated words different from KV-016 |
|---|---|---:|---|---:|
| [Synchronized control](../engineering/gds/eco11/hbf_rd_plane.sv) | `rtl-3ce241ce1ace8578` | 29 | `anything` | 192 / 512 |
| [Host retry only](../engineering/gds/eco11/host/hbf_rd_plane.sv) | `rtl-f0db4546607256f9` | 30 | None | 0 / 512 |
| [Internal retry only](../engineering/gds/eco11/internal/hbf_rd_plane.sv) | `rtl-51a374183d1a0a21` | 29 | `anything` | 192 / 512 |
| [Both changes](../engineering/gds/eco11/both/hbf_rd_plane.sv) | `rtl-bc15a4ad4eff5a38` | 30 | None | 0 / 512 |
| [Complete local plane](../engineering/gds/eco10/hbf_rd_plane.sv) | `rtl-09c7920836365d2a` | 30 | None | 0 / 512 |

The first row reuses the [original synchronized read suite](RegressionECO11.md). The four new runs add 119 passes and one failure across 120 executions. Each ran Verilator 5.046 and cocotb 2.1.0 with seed 909, `PL_LG=5 SCR=0 LAY=1`. Both failing runs sensed page `0x4014` at level 1 on plane 20. The checker expected page `0x8014` at level zero.

A separate [probe](../engineering/gds/eco11/probe.sv) ran all five planes in simulation. The [capture bench](../engineering/gds/eco11/capture.sv) collects every 32-bit response, including errors. The importer checks the complete ordered seed sequence and compares each word with the real [KV-016 trace](evidence/eco10/board.log). It also requires the synchronized control to reproduce the [KV-017 failure trace](evidence/eco11/board.log). The differences were confined to cases 0, 1 and 3 with 64 differences each. All other cases matched.

## What should firmware expect?

After a write invalidates a failed read, the host may still have a retry queued for that row. The patch remembers the invalidation in each resident slot. A fresh host read requesting a higher level on the same failed row starts at level zero. Reusing the slot or consuming its tag clears the remembered invalidation. The change leaves unrelated rows, successful reads and same-level requests alone.

Keep the [firmware workaround](RetryECO11.md) on the synchronized design. The hardware results remain KV-016 on the original local plane and KV-017 on the synchronized plane. The new variants have simulation evidence only. A single seed for the complete read suite cannot establish correctness under all concurrent traffic.

## What needs a new physical run?

The [patch](../engineering/gds/eco11/host/retry.patch) was checked and applied to a clean copy of the synchronized file. The result matched the plane recovered from the [private archive](../engineering/records/archives/gds-20261231-eco11-isolation.json) by SHA-256, `29080b58293233debc37946c579fe49703a6a35056a055644f9c38d1453a9577`. The development worktree already has additional retry handling. Applying the patch there would mix versions.

The read parent uses abstract directories. A change inside the plane requires independent directory synthesis and timing review even if the parent netlist hash stays the same. The patch has no new bitstream, P&R checkpoint or GDS credit. The [ECO11 partial die](ChannelECO11.md) and [parent history](ParentECO11.md) remain unchanged.

Use `python3 tools/context.py eco11-isolate-host --full` to trace the variant. Query [the database](../db/soc.sqlite) to distinguish the probe trace from the full read result.

```sql
SELECT variant, version, plane_sha256, passed, failed, failed_tests,
       seeds, mismatches, simulation_only, reference_job,
       archive, trace, read_archive, read_xml
FROM eng_retry_isolation
ORDER BY mismatches, variant;
```
