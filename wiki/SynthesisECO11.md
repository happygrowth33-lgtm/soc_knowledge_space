# Which RTL changes require new placement?

[Engineering dashboard](../engineering.html#gds) · [Synthesis runs](evidence/eco11/synthesis.json) · [Tool and library hashes](evidence/eco11/synthesis-tools.json) · [Restore originals](../engineering.html#archive/gds-eco11-synthesis)

The synchronized read parent reproduced the ECO7 linked netlist exactly. The synchronized data path and adapter produced different netlists. These two need fresh placement. The local worktree reproduced all three earlier linked netlists byte for byte.

This comparison covers seven differences between the [worktree](evidence/eco10/worktree.json) and [design commit adbdae87](evidence/eco10/sdd.json). It tracks the routed directory and the physical adapter receiver separately because both are additional inputs to the partial GDS.

## Three parent blocks

We reran the original synthesis scripts using Yosys 0.64, Slang and the same five ASAP7 slow-corner libraries. Read and data use a 1,000 ps target. The adapter uses 950 ps. Counts exclude hard macros. The netlist columns give SHA-256 prefixes after checking and removing parameter decorations for the read children.

| Parent | Local cells | Design cells | Local linked netlist | Design linked netlist | Pins | Macros |
|---|---:|---:|---|---|---:|---:|
| Read | 62,065 | 61,679 | `2aa0600f789b` | `53698a1a56f8` | 6,827 | 56 |
| Data | 83,727 | 81,289 | `0c07ab06f9ae` | `ea79b737cc73` | 4,421 | 11 |
| Adapter with physical RX | 62,367 | 62,266 | `e15d35f04fea` | `0c433a5e43e6` | 8,631 | 16 |

* The synchronized read restored the earlier fill and crossbar logic. Its seven RTL files, boundary declarations and linked netlist match ECO7. The new synthesis script retains the ECO8 bank-buffer declaration. This unused declaration leaves the linked bytes unchanged. Confirm that placement inputs and timing constraints also match before considering a checkpoint for reuse.
* The data changes cover the command interface, write datapath and write-plane scheduler. Compare [eco11-data](../engineering.html#rtl/eco11-data) with [eco8-data](../engineering.html#rtl/eco8-data).
* The adapter package changed. Both physical cuts retain the banked receiver inherited from ECO7. To isolate this choice, we also synthesized the ordinary RTL receiver on each tree. The worktree used 62,168 cells and the design used 61,959. Neither ordinary-receiver result represents the routed adapter.

The physical checks compared top-level port directions and widths, hard macro names, masters, parameters and connection widths, placement and pin files, macro LEFs and both timing corners. All matched at each parent boundary. These checks establish compatibility with the same floorplan. They cannot establish function, congestion, timing closure or GDS readiness.

## The read plane is a separate implementation

The parent sees four black-box directories. A change to `hbf_rd_plane.sv` can therefore leave the parent netlist untouched. We synthesized the plane separately with the directory input configuration (`NP_Q=0`) and the probe input configuration (`NP_Q=1`). Both use a 16-bit row, ten offset bits and an eight-bit counter. We also flattened each complete directory with `PL_LG=7`, `NP_Q=0` and `LAT_Q=0` at the original 900 ps synthesis target.

| Inputs | Plane cells, NP_Q=0 | Plane cells, NP_Q=1 | Directory cells | Directory SHA-256 |
|---|---:|---:|---:|---|
| Local worktree | 621 | 655 | 24,840 | `c7dd6e93cf13` |
| Synchronized design | 644 | 621 | 25,617 | `46e00d74050d` |
| Routed slice0 sources | 670 | 684 | 25,953 | `9b0528cd48f1` |

All three directories expose the same 396 signal pins. Only the slice0 run reproduced the netlist in [the existing directory layout](../engineering.html#archive/gds-slice0-fit). Each directory run used its own wrapper and plane. The isolated plane runs keep changes in the directory wrapper out of that comparison. The standalone counts are ASIC mapping results, separate from the [KV260 measurements](RetryECO10.md).

## Write scheduler experiments

The [same-bench regression records](evidence/eco11/simulations.json) show why a smaller mapped design can still fail. Each candidate changes only `hbf_wr_pln.sv` relative to the local data cut. All 17 data RTL files matched the corresponding simulation manifest. The reservation limit covers planes that have been taken but have yet to begin work.

| Candidate | Cells | Area (µm²) | Linked SHA-256 | Directed write results |
|---|---:|---:|---|---|
| [Local, TAKE=3](../engineering.html#rtl/eco8-data) | 83,727 | 10,277.59 | `0c07ab06f9ae` | Seed 1 exceeded the 200-cycle overhead bound at 228. |
| [TAKE=2](../engineering.html#rtl/eco11-repair) | 83,965 | 10,298.92 | `675409040819` | Seed 2 reached 210 cycles. |
| [TAKE=1](../engineering.html#rtl/eco11-single) | 83,716 | 10,277.59 | `a5605b340a60` | Both seeds failed the simultaneous start test. |
| [TAKE=2 with a retirement check](../engineering.html#rtl/eco11-drain) | 84,033 | 10,302.52 | `998012bea5a3` | Both seeds passed 46 checks each. |

The last candidate allows a first reservation to preserve progress. It delays a second reservation if any plane is in `P_END` or `P_KEPT`. The mapped cost against the local cut is 306 standard cells and 24.93 µm². The two passing seeds support further P&R experiments. Full controller throughput, longer contention runs, extracted timing and release approval remain open.

## How to inspect the records

The database tracks 20 mapping jobs. Look up the parent model for P&R identity and the synthesis row for the actual script, tool inputs and linked product. The source receiver controls use `rtl-sdd` and `rtl-worktree`. The physical receiver experiments use `sdd` and `worktree`. The two plane parameter settings share RTL file identities and have separate synthesis scripts.

```sql
SELECT s.build, v.label, s.block, s.logic, s.macros, s.pins, s.period_ps,
       round(s.area_um2, 2) AS cell_area_um2, s.netlist_sha256,
       s.archive, s.prefix
FROM eng_parent_synthesis s
JOIN rtl_version v ON v.id = s.version
ORDER BY s.block, s.build;
```

The [synthesis inventory](evidence/eco11/synthesis.json) links the output to its source files and recipe. The [private archive](../engineering.html#archive/gds-eco11-synthesis) retains the original scripts, logs, source cuts and generated netlists. Cell areas come from the slow-corner Liberty models before routing. Hard macros, routing overhead and clock trees are excluded.
