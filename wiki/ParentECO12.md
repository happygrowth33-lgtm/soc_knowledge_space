# Which designs changed, and why did P&R run again?

[Engineering dashboard](../engineering.html#gds) · [Parent builds](parent-runs.csv) · [Which RTL is in the die?](VersionAudit.md) · [Rebuild checks](ParentCI.md) · [Archive index](../engineering/records/archives/gds-20261231-eco12.json)

**The host retry fix required a new FPGA image and a new directory implementation.** The read, data and adapter parent experiments reused existing synthesis outputs. They test placement, buffering and routing. The partial die still uses the older parent layouts. Select a build ID to see exactly what changed.

| Question | What to inspect | What the evidence establishes |
|---|---|---|
| Did the patch fix the observed retry failure? | [KV-018](RetryECO12.md) and [the RTL change](../engineering/gds/eco11/host/retry.patch) | The patched plane passed all 512 hardware cases. It corrected 192 failures and preserved 320 previously correct results. NAND responses were modeled. |
| Does it work after ASIC routing? | [Directory builds](DirectoryECO12.md) | The host implementation passed 128 directed gate-level tests. Its synchronized control failed 64. Both miss the 900 ps setup target. |
| Did a new parent RTL version force P&R? | [Per-build inputs](evidence/eco12/runs.json) and `eng_parent_rerun` | Each physical trial has a reference with the same RTL identity and linked netlist. The physical recipe and output hashes identify the new build. |
| What happened to the adapter? | [Extracted timing and independent DRC](AdapterECO12.md) | Physical taps removed 256,953 tap-spacing violations. The buffer trees fixed the original setup path. Other paths still miss setup and hold. |
| Did the directory selector change the netlist? | [One-hot experiment](DirectoryECO13.md) | The new RTL needed a fresh implementation. Its worst SS setup path regressed and the die still uses its earlier directory. |
| Which designs reached the die? | [ECO12](ChannelECO12.md) through [ECO19](ChannelECO19.md) | The upper wiring changed. The ECO7 adapter, ECO8 read and data parents and previously selected directory are still in place. |

## Trace a version before comparing numbers

The [ECO12 checkout](evidence/eco12/worktree.json) was captured at 15:32 UTC on 31 December 2026. All 28 tracked input hashes match [ECO11](evidence/eco11/worktree.json). Seven paths differ from the synchronized [SDD capture](evidence/eco10/sdd.json). The host-only patch is a separate version. These comparisons cover the listed paths and the recorded time.

Follow `rtl_file` → `rtl_version` → `eng_parent_model` → `rtl_build` → `eng_parent_step`. The RTL identity covers the files consumed at that level. A child represented by an abstract model needs its own evidence. The same parent netlist can therefore accompany different child RTL.

- **Same RTL and same netlist.** Check the physical reference, the recipe hash and the starting checkpoint. For a restart, the source ODB digest must match the exact prior stage. A fresh placement has no restart hash.
- **Different RTL versions.** Compare the file manifests, synthesis options and linked netlists first. Use `eng_parent_comparison` for different versions under a matched physical recipe. A comparison across different recipes cannot isolate the effect of RTL.
- **A change in a private checkout.** Capture it and compare its manifest. [Parent CI](ParentCI.md) sees published evidence and any checkout explicitly passed for review. It cannot see unrecorded edits. The synchronized design, the local worktree and a diagnostic patch each have their own scope.
- **Firmware release decisions.** Keep the original [KV-017 failure](RetryECO11.md) attached to its source. [KV-018](RetryECO12.md) covers the host retry behavior for a single read plane. The test does not qualify the complete NAND path or the partial die.

The [extended audit](VersionAudit.md) adds the 15 RTL paths missing from the original capture. It distinguishes the selected data implementation from the local scheduler and the patched read directory from the local directory.

The reference run is the control for a comparison. The restart parent identifies where execution actually began. For example, the data resize trial loads the ECO11 combo data database after branching. It runs repair, legalization, clock-tree synthesis, global routing and both timing corners on the same netlist.

```sql
SELECT r.build, r.label, r.reference_run, r.same_rtl, r.same_netlist,
       r.start_reason, l.resumed_from, r.restart_stage, r.restart_sha256,
       r.cell_delta, r.overflow_delta, r.ss_setup_delta_ps, r.in_candidate
FROM eng_parent_rerun r
JOIN eng_parent_lineage l USING (build)
WHERE r.batch = 'eco12'
ORDER BY r.build
```

## Two ways to reduce timing failures

The first four placements use the actual slow-corner macro models. The previous placement script looked for a typical-corner file that was absent. It gave macro pins zero timing offsets during placement. The subsequent timing analysis still read the correct libraries. The new placer records each library digest and fails if the required arcs are missing. Across the four runs it matched 30,922 pin occurrences in 18 model loads.

Four other trials resume from the earlier branched databases. OpenROAD repairs long wires at a 120 µm limit with 10% margins for capacitance and slew. Across those runs it inserted 163,731 buffers. [Connectivity checks](evidence/eco12/links.json) compare signal endpoints before and after buffering and check the changed cell functions in both libraries. This check ends before clock-tree synthesis. Detailed route and LVS remain separate gates.

The table shows global-route estimates against a **1,000 ps** target. All slack values are in ps. Cell counts exclude macros. Overflow measures excess demand for routing resources. It does not count open nets. `baseline` uses the ECO8 read netlist. `data` uses ECO8 data, `drain` uses the local ECO11 scheduler, and `syncdata` uses the synchronized ECO11 data model.

| Build after `eco12-` | Cells | Overflow | SS setup | SS hold | FF setup | FF hold |
|---|---:|---:|---:|---:|---:|---:|
| libaware-baseline | 71,295 | 2,798,275 | -6522.587 | -938.214 | -5628.925 | -635.819 |
| libaware-data | 90,932 | 504,402 | -4827.481 | -1005.541 | -1704.309 | -567.816 |
| libaware-drain | 92,415 | 1,916,963 | -6944.862 | -1067.409 | -2674.893 | -537.946 |
| libaware-syncdata | 88,061 | 2,224,541 | -7834.113 | -1166.485 | -2798.468 | -611.674 |
| resize-baseline | 148,815 | 5,585,135 | -5894.543 | -852.428 | -2189.280 | -568.103 |
| resize-data | 115,779 | 1,607,827 | -3209.712 | -966.263 | -913.474 | -454.030 |
| resize-drain | 128,864 | 4,067,343 | -5929.699 | -985.675 | -2115.361 | -483.174 |
| resize-syncdata | 112,096 | 1,312,745 | -3029.032 | -888.349 | -829.655 | -396.728 |

**The best congestion result and the largest timing gain came from different changes.** On the original data model, reading macro delays cut overflow from 980,021 to 504,402 and improved SS setup by 234.240 ps. On the same data model, resizing improved SS setup by 1,852.009 ps but raised overflow by 627,806. The synchronized data model gained 4,163.672 ps of SS setup after repair. It still missed the target by 3,029.032 ps.

All 16 [power reports](evidence/eco12/power.json) warn that vectorless activity propagation failed to converge. Use these figures only for diagnosis. Measure switching activity on the intended workloads before making power-budget decisions.

## Does moving repair buffers help?

The [spread trials](evidence/eco12/spread/runs.json) repeat the same long-wire repair, then move the cells and repeaters with a cost based on driver and sink locations before legalization. The comparison is against the resize runs. Both arms independently read the same ECO11 branched ODB. The [endpoint hashes, added buffers and changed cell counts](evidence/eco12/spread/links.json) match for each pair. CTS can still change the final number of cells.

| Build after `eco12-` | Cells | Overflow | SS setup | SS hold | FF setup | FF hold |
|---|---:|---:|---:|---:|---:|---:|
| spread-baseline | 149,696 | 4,718,713 | -6202.628 | -898.865 | -2749.456 | -594.034 |
| spread-data | 116,202 | 1,335,764 | -2811.713 | -931.424 | -764.977 | -448.971 |
| spread-drain | 128,882 | 3,754,600 | -6057.927 | -936.811 | -2160.874 | -453.687 |
| spread-syncdata | 113,032 | 1,079,665 | -2643.544 | -903.891 | -657.059 | -420.710 |

Overflow fell on all four designs. SS setup improved by 397.999 ps on the original data model and 385.488 ps on the synchronized data model. It worsened by 308.085 ps on read and by 128.228 ps on the local scheduler. No variant clears routing or timing. [Power reports](evidence/eco12/spread/power.json) retain the activity warnings.

## Is more routing effort enough?

The [data reruns](evidence/eco12/negotiate/runs.json) reused the ECO11 clock-tree databases with exactly the same cells, nets and timing constraints. OpenROAD used 12 extra congestion iterations. The router added substantial detours. On the original data netlist, total wire length rose from 2,957,378 to 3,778,356 µm for a reduction of only 14,323 overflow units. The SS setup loss was 9,328.533 ps. More iterations alone did not resolve the capacity shortfall.

| Build after `eco12-` | Cells | Overflow | SS setup | SS hold | FF setup | FF hold |
|---|---:|---:|---:|---:|---:|---:|
| negotiate-data | 90,245 | 965,698 | -14390.254 | -1483.009 | -8155.277 | -866.318 |
| negotiate-drain | 90,326 | 1,991,208 | -23161.656 | -1155.716 | -20323.004 | -625.400 |
| negotiate-syncdata | 87,884 | 781,891 | -12154.975 | -1094.996 | -8520.654 | -567.096 |

The separate [adapter hold repair](AdapterECO12.md) resumed from the buffer-tree CTS checkpoint. OpenROAD completed detailed routing with zero markers. Extracted SS hold improved by 56.932 ps to -120.715 ps. SS setup worsened by 34.722 ps to -781.658 ps. Of 39,018 independent violations, 4,320 match the fixed SRAM pin and supply geometry. Their spacing is 24 nm against a 40 nm check. Resolve the SRAM boundary with the macro owner before using the layout as a physical model.

## Find the raw evidence

The dashboard links a build to its input manifest, intermediate checkpoints, timing and power reports. Git keeps reviewable summaries and [archive receipts](../engineering/records/archives/gds-20261231-eco12.json). Authorized engineers can restore the recorded object generation from the private bucket and verify the archive and individual file digests. To identify the exact data implementation that produced a result, run the following query on [the database](../db/soc.sqlite).

```sql
SELECT h.build, h.label, h.netlist_sha256, i.mapped_by, h.build_sha256,
       s.stage, s.instances, s.archive, s.odb, m.sha256 AS checkpoint_sha256
FROM eng_parent_history h
JOIN eng_parent_inputs i USING (build)
JOIN eng_parent_step s USING (build)
JOIN eng_member m ON m.archive = s.archive AND m.path = s.odb
WHERE h.build = 'eco12-resize-data'
ORDER BY s.epoch, s.stage
```
