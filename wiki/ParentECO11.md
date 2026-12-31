# ECO11 RTL changes, physical trials and partial GDS

[Dashboard](../engineering.html#gds) · [All 82 parent runs](parent-runs.csv) · [Synthesis](SynthesisECO11.md) · [Simulations](RegressionECO11.md) · [KV260](RetryECO11.md) · [Adapter](AdapterECO11.md) · [Channel](ChannelECO11.md)

**Nine of 18 P&R runs used changed RTL.** Two remapped the synchronized read logic to an existing ECO7 netlist, two tried different physical settings on existing RTL and five resumed from earlier placed databases. All 18 miss setup and hold. The [partial GDS](ChannelECO11.md) adds 12,714 upper nets per channel to ECO10. It retains the previous parent blocks.

The [subsequent retry experiment](RetryIsolation.md) corrected the observed failure with one RTL file change in simulation. Its [separate archive](../engineering/records/archives/gds-20261231-eco11-isolation.json) is additional to the 26 original objects. No new P&R result is attributed to that change.

## What changed in the sources?

The [synchronized design](evidence/eco10/sdd.json) differs from both [the earlier worktree](evidence/eco10/worktree.json) and [the new local capture](evidence/eco11/worktree.json) on 7 of the 28 tracked paths. The local captures differ on one file, `hbf_wr_pln.sv`. Use the manifest for each build because simulation, synthesis, physical design and board tests include different sets of sources.

- **Read.** The synchronized read parent matches the ECO7 linked netlist. Its abstract directories hide differences in the read plane. The complete synchronized read simulation failed one of 30 checks. [KV-017](RetryECO11.md) reproduced 192 incorrect retry outcomes in 512 cases on the synchronized plane. The earlier local plane passed KV-016. Keep the two results attached to their exact versions.
- **Write.** The original local scheduler needed 228 cycles above program time against a 200-cycle limit. The [new scheduler](../engineering/gds/eco11/hbf_wr_pln.sv) allows two reservations while preventing a second one when the plane retires. It passed [276 checks on six seeds](RegressionECO11.md) with 146–170 cycles of overhead. The data parent grew from 83,727 to 84,033 mapped standard cells. The local worktree includes this change. The assembled die does not.
- **Adapter.** The synchronized package changes the linked netlist even with the same physical RX. The [standalone stream](AdapterECO11.md) finished detailed routing. Its extracted SS setup and hold slack are −1,769.841 and −162.091 ps. OpenROAD reported zero route markers. The independent ASAP7 deck reported 301,081 violations, including 256,953 tap coverage failures. Register activity failed to converge at both corners, so use the power figures only as preliminary estimates.

## Which physical changes helped?

[Run records](evidence/eco11/runs.json) cover seven linked netlists, 13 physical recipes, 93 stage checkpoints and 36 corner estimates. For the 17 read and data runs, a comparison that contracted inserted buffers preserved the original signal endpoints. The adapter has a separate routed geometry check. No timing exception was added.

| Comparison | Result and decision |
|---|---|
| Read baseline with a shared vertical spine | Resuming `eco10-lane-baseline` improved SS setup by 1,904.344 ps but increased overflow by 84,138. The result still misses setup by 5,058.616 ps. |
| Reset with targeted buffers or a shared spine | Both runs resumed `eco10-wide-reset`. The spine improved setup by 992.979 ps and increased overflow by 55,284. The baseline and reset spine runs use different placements. |
| Synchronized data with eight RAMs shifted 4.32 µm | Compared with `tile-syncdata`, `strip-syncdata` reduced overflow by 401,419 to 782,405. Setup lost 265.361 ps. |
| Original data with RAM shift and earlier branching | `combo-data` improved setup by 2,555.246 ps and reduced overflow by 177,544 against `eco10-tile-data`. The remaining violations preclude promotion. |
| Scheduler change with the same combined recipe | `combo-drain` increased overflow from 980,021 to 1,901,092 and lost 2,458.933 ps of setup against `combo-data`. All four scheduler trials need further work. |

The `fan16` and `fan24` experiments lower the threshold for branching from 64 sinks to 16 or 24. Two original data runs reused the placed `eco10-tile-data` database. The new RTL required fresh placement. Compare the four matched pairs in `eng_parent_lineage` before attributing a change to RTL.

## Global route estimates

Slack is in ps. Read and data target 1,000 ps. The adapter targets 950 ps. Standard cell counts include physical buffering at this stage. Overflow measures routing demand above capacity. The adapter's [extracted results](AdapterECO11.md) supersede its estimates for timing review.

| Build after `eco11-` | RTL | Cells | Overflow | SS setup | SS hold | FF setup | FF hold |
|---|---|---:|---:|---:|---:|---:|---:|
| [combo-syncdata](../engineering.html#build/eco11-combo-syncdata) | [eco11-data](../engineering.html#rtl/eco11-data) | 87,884 | 816,763 | -7192.704 | -1100.855 | -2145.730 | -572.179 |
| [fan24-syncdata](../engineering.html#build/eco11-fan24-syncdata) | [eco11-data](../engineering.html#rtl/eco11-data) | 87,851 | 1,244,366 | -6928.280 | -1160.772 | -2400.697 | -621.082 |
| [strip-syncdata](../engineering.html#build/eco11-strip-syncdata) | [eco11-data](../engineering.html#rtl/eco11-data) | 87,903 | 782,405 | -7336.396 | -1156.534 | -2845.823 | -623.101 |
| [tile-syncdata](../engineering.html#build/eco11-tile-syncdata) | [eco11-data](../engineering.html#rtl/eco11-data) | 86,683 | 1,183,824 | -7071.035 | -974.341 | -3106.400 | -471.421 |
| [combo-drain](../engineering.html#build/eco11-combo-drain) | [eco11-drain](../engineering.html#rtl/eco11-drain) | 90,326 | 1,901,092 | -7520.654 | -925.137 | -2985.988 | -445.069 |
| [fan16-drain](../engineering.html#build/eco11-fan16-drain) | [eco11-drain](../engineering.html#rtl/eco11-drain) | 89,807 | 1,832,018 | -6556.390 | -1080.962 | -2372.971 | -567.721 |
| [strip-drain](../engineering.html#build/eco11-strip-drain) | [eco11-drain](../engineering.html#rtl/eco11-drain) | 89,397 | 1,819,643 | -8837.305 | -916.725 | -3949.022 | -440.146 |
| [tile-drain](../engineering.html#build/eco11-tile-drain) | [eco11-drain](../engineering.html#rtl/eco11-drain) | 90,537 | 1,804,292 | -7644.147 | -855.187 | -3198.245 | -369.808 |
| [combo-data](../engineering.html#build/eco11-combo-data) | [eco8-data](../engineering.html#rtl/eco8-data) | 90,245 | 980,021 | -5061.721 | -995.561 | -1657.345 | -487.230 |
| [fan16-data](../engineering.html#build/eco11-fan16-data) | [eco8-data](../engineering.html#rtl/eco8-data) | 90,046 | 1,246,299 | -5169.862 | -1146.730 | -1973.762 | -622.084 |
| [fan24-data](../engineering.html#build/eco11-fan24-data) | [eco8-data](../engineering.html#rtl/eco8-data) | 89,575 | 1,212,725 | -5208.499 | -990.372 | -1911.375 | -480.292 |
| [strip-data](../engineering.html#build/eco11-strip-data) | [eco8-data](../engineering.html#rtl/eco8-data) | 89,719 | 926,465 | -7688.653 | -1026.292 | -3246.683 | -510.319 |
| [lane-syncread](../engineering.html#build/eco11-lane-syncread) | [eco7-read](../engineering.html#rtl/eco7-read) | 69,675 | 1,806,529 | -7474.789 | -759.063 | -4302.180 | -511.040 |
| [wide-syncread](../engineering.html#build/eco11-wide-syncread) | [eco7-read](../engineering.html#rtl/eco7-read) | 70,540 | 1,687,434 | -6495.485 | -1157.779 | -4721.461 | -802.169 |
| [trunk-baseline](../engineering.html#build/eco11-trunk-baseline) | [eco8-read](../engineering.html#rtl/eco8-read) | 74,221 | 1,744,293 | -5058.616 | -902.558 | -3764.490 | -627.454 |
| [tap-reset](../engineering.html#build/eco11-tap-reset) | [eco9-reset](../engineering.html#rtl/eco9-reset) | 72,946 | 1,724,674 | -5177.141 | -1264.361 | -3958.333 | -902.599 |
| [trunk-reset](../engineering.html#build/eco11-trunk-reset) | [eco9-reset](../engineering.html#rtl/eco9-reset) | 73,766 | 1,738,319 | -5097.195 | -1059.762 | -3833.276 | -729.191 |
| [adapter-syncadapter](../engineering.html#build/eco11-adapter-syncadapter) | [eco11-adapter](../engineering.html#rtl/eco11-adapter) | 72,586 | 0 | -1750.987 | -250.892 | -406.363 | -6.577 |

## Can we budget power from these results?

All 36 global route estimates and both extracted adapter estimates use default switching activity. Every [power report](evidence/eco11/power.json) carries `STA-2402` because register activity failed to converge after 50 passes. Eighteen reports also carry `STA-2403` because some pins reached a slew-based activity limit. Use these values only for preliminary review. Obtain representative switching traces before budgeting power. Query `eng_parent_power_report` by build, corner and stage for the estimate in mW, warning codes, archive path and SHA-256.

## Trace a run to its original files

Use `python3 tools/context.py eco11-combo-drain --full` or open the linked run above. The following query on [the database](../db/soc.sqlite) distinguishes the earlier physical checkpoint from a matching RTL control and the layout actually used in the die.

```sql
SELECT l.build, l.label, l.start_reason, l.netlist_sha256, l.recipe,
       l.resumed_from, l.restart_stage, l.restart_sha256,
       l.matched_rtl_baseline, d.reference_run, l.in_candidate, l.archive
FROM eng_parent_lineage l
LEFT JOIN eng_parent_physical_delta d USING(build)
WHERE l.batch='eco11'
ORDER BY l.build;
```

The [private archive catalog](../engineering/records/archives/gds-20261231-eco11.json) pins 26 objects totaling 2,468,951,004 bytes. The [partial die](../engineering.html#archive/gds-eco11-assembly) restored from its recorded object generation matched the local compressed stream byte for byte. Its SHA-256 is `422dbe2a3e61e298da14f9924def392d1a07fa5bf4f1704a9683801f34bdbc8f`.

Follow `eng_upper_ancestry` from ECO11 through ECO10 to ECO8, then inspect `eng_candidate_parent`. The die still uses the ECO8 read and data clock trees and routed ECO7 adapter. Each of its 16 channels has 19,464 open upper nets. Memory layouts remain abstract. Full-chip timing, routing, DRC and LVS remain open.
