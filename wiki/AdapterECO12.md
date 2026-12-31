# ECO12 UCIe adapter well taps and timing

[Physical build](../engineering.html#build/eco12-adapter-tap) · [Original files](../engineering.html#archive/gds-eco12-adapter) · [ECO11 adapter](AdapterECO11.md) · [Run summary](evidence/eco12/adapter/summary.json)

**Both standalone layouts pass the 30 µm well tap check. Both still fail timing and independent DRC.** The [second run](#what-changed-after-rebuilding-the-control-trees) improves setup timing but leaves an M4 spacing error in the router report. The adapter remains separate from the base die. Its 16 retry SRAMs have outlines and M4 terminals only. This run gives no credit for SRAM internals, a full chip layout, FPGA behavior or signoff.

## Why run P&R again on the same RTL?

The ECO11 and both ECO12 builds use RTL version `rtl-85b7692859cdde80` and the same 62,266-cell mapped netlist, whose SHA-256 begins `0c433a5e43e6`. All eight RTL inputs, the macro positions, terminal map, ASAP7 library, OpenROAD version and normalized timing constraints match [ECO11](evidence/eco11/adapter-stream.json). The clock period remains 950 ps. The layout needed a new placement because well taps occupy sites in the standard cell rows.

OpenROAD placed `TAPCELL_ASAP7_75t_R` at the row boundaries and within the rows using a 20 µm distance setting and a 0.54 µm macro halo. It rebuilt the clock tree, routed the design and placed both available sizes of ASAP7 filler in the remaining sites. The trial used eight threads, up from three. The comparison measures the combined effect of the new physical run.

| Checkpoint | Instance count | What changed |
|---|---:|---|
| Floorplan through legalized placement | 68,455 | 62,266 mapped cells, 16 SRAMs and 6,173 taps |
| Electrical repair | 77,852 | 9,397 additional instances |
| Clock tree through detailed routing | 78,844 | 72,655 standard cells plus SRAMs and taps |
| Final layout | 702,091 | 623,247 physical fillers added after routing |

The [stream record](evidence/eco12/adapter/stream.json) distinguishes the 72,655 logic, clock and buffer instances from taps and fillers. KLayout and gdstk reopened the 435.456 × 86.400 µm GDS with 83 cell definitions and no unresolved references. All 8,631 signal terminals and 202 supply stripes were checked.

## What passed on the tap layout?

Global overflow was zero. OpenROAD reduced its detailed routing markers from 19,931 to zero. The [independent connectivity check](evidence/eco12/adapter/connect.json) matched the routed netlist across 702,091 instances, 78,844 nets and 1,634,414 pins. It found no opens, shorts or missing via metal. Each supply forms one connected piece. Two unattached metal fragments remain, one on M3 and one on M4. The longest is 44 nm.

The [independent ASAP7 check](evidence/eco12/adapter/deck.json) covered 266 rules in 45 windows. The same checker as ECO11 tests each active device region against taps of the appropriate polarity. It expands the tap shapes to measure the distance needed to reach every region, with a 0.05 µm search tolerance.

| Device type | Regions checked | Tap shapes | Farthest distance | Beyond 30 µm |
|---|---:|---:|---:|---:|
| NMOS | 128,874 | 6,173 | 9.96 µm | 0 |
| PMOS | 128,217 | 6,173 | 9.96 µm | 0 |

| Independent marker count | [ECO11](evidence/eco11/adapter-deck.json) | ECO12 | Change |
|---|---:|---:|---:|
| Well tap coverage, `ACTIVE.LUP.1` | 256,953 | 0 | −256,953 |
| Other cell geometry | 29,422 | 22,845 | −6,577 |
| Routed metal and vias | 14,706 | 14,749 | +43 |
| **Total** | **301,081** | **37,594** | **−263,487** |

Gate spacing markers under `GATE.S.1` fell from 6,583 to six. M4 accounts for 12,749 of the remaining wire markers. Inspect the `M4.S.5`, `M4.S.2`, `M4.S.3` and `M4.S.4` categories in `layout/deck.lyrdb.gz` before changing access around SRAM terminals. Check the 9,752 cell-origin `V1.S.4` markers against the library cells separately from the 510 wire-origin markers of that rule.

## What limits timing on the tap layout?

The [timing summary](evidence/eco12/adapter/summary.json) separates global estimates from the two extracted SPEF runs. Both power grids passed at both corners. Negative slack means a timing violation.

| Stage | Corner | Setup slack (ps) | Hold slack (ps) | Electrical violations | Vectorless power (mW) |
|---|---|---:|---:|---:|---:|
| ECO11 extracted | SS | −1,769.841 | −162.091 | 196 | 74.6 |
| ECO12 global estimate | SS | −1,897.516 | −250.279 | 29 | 74.7 |
| ECO12 extracted | SS | −1,940.369 | −166.194 | 181 | 74.6 |
| ECO11 extracted | FF | −377.278 | −36.891 | 1 | 89.7 |
| ECO12 global estimate | FF | −385.587 | −9.248 | 0 | 89.9 |
| ECO12 extracted | FF | −404.144 | −32.186 | 0 | 89.7 |

Both extracted setup results worsened. Every ECO12 power report carries `STA-2402`. Activity propagation failed to converge after 50 passes, so the power numbers are preliminary.

The worst setup path at both corners runs from `_110848_` to `_112017_`. In the mapped netlist, `_000063_` drives 2,047 input pins and `_035002_` drives 4,083. The SS path traverses both trees. The 34 inserted buffer stages account for 2,516.708 ps in the path report. This led to a second experiment with a separate physical build and the same clock, I/O delays and loads.

## What changed after rebuilding the control trees?

[Control tree build](../engineering.html#build/eco12-adapter-tree) · [Original files](../engineering.html#archive/gds-eco12-adapter-tree) · [Timing and recipes](evidence/eco12/adapter/tree/summary.json) · [GDS record](evidence/eco12/adapter/tree/stream.json)

The second run restarted from the exact placed database of `eco12-adapter-tap`. It grouped 27,171 loads on 24 high-fanout nets by physical location. The new trees have up to five branches per level and up to 12 loads per leaf. Three gates that produce other shared control signals received dedicated short branches.

The [pre-repair check](evidence/eco12/adapter/tree/proof.json) collapsed 4,020 new noninverting buffers and recovered all 68,453 original signal groups and 209,452 terminals. The [postroute check](evidence/eco12/adapter/tree/terminal-proof.json) repeated this comparison through repair and clock insertion, checking resized cell functions against both Liberty corners. It found the same terminal groups in both routed designs. The path to `_055635_/A` went from 11 inserted buffers to one. The path to `_087944_/A` went from 21 to six.

The original path now passes at both corners. Its inserted buffer count fell from 34 to nine. SS delay through these buffers fell from 2,516.708 ps to 535.639 ps.

The following results use each layout's extracted SPEF. The first two rows compare the same endpoints, `_110848_` to `_112017_`, through the same two control gates. The other rows use the worst path anywhere in the adapter.

| Measurement | Tap layout (ps) | Rebuilt trees (ps) | Change (ps) |
|---|---:|---:|---:|
| Original setup path, SS | -1,940.369 | 64.963 | +2,005.332 |
| Original setup path, FF | -404.144 | 486.768 | +890.912 |
| Worst setup, SS | -1,940.369 | -746.936 | +1,193.433 |
| Worst hold, SS | -166.194 | -177.647 | -11.453 |
| Worst setup, FF | -404.144 | -268.877 | +135.267 |
| Worst hold, FF | -32.186 | -34.352 | -2.166 |

The slow corner now runs from `_108430_` to `u_retry.m.col[15].u_ram`. The fast corner runs from `r_pl_data[2018]` to `_116344_`. Electrical violations increased from 181 to 267 at SS and from zero to five at FF. Extracted power estimates are 74.7 mW SS and 89.7 mW FF, with the same activity warning.

Global overflow remained zero. The router reduced 22,048 markers to one. The remaining M4 spacing violation involves `ram_wdata[1175]` and retry SRAM column 9, at (235.372, 54.912) to (235.440, 54.936) µm. This makes the tree run a timing experiment. Keep the zero-marker tap run available for comparison.

The [connectivity check](evidence/eco12/adapter/tree/connect.json) matched 689,093 instances including 72,138 standard cells, 6,173 taps, 610,766 fillers and 16 abstract SRAMs. It recorded 3 unattached fragments. The [independent deck](evidence/eco12/adapter/tree/deck.json) reported 38,372 markers including 15,530 on wires and vias. No device region exceeded 30 µm to a well tap. The farthest distance measured 9.96 µm for both device types.

For the next run, inspect M4 access around column 9 and reduce the delay to the retry memory. Recheck both setup and hold at 950 ps. Keep the reset recovery, output hold and SRAM model checks in scope.

## Reproduce the comparison

Restore `layout/ucie_adapter_wrap_ECO12.gds.gz` from [gds-eco12-adapter](../engineering.html#archive/gds-eco12-adapter). The archive includes the mapped input at `variants/syncadapter/locked.v`, the placement and routing recipe at `recipe/run.tcl`, the final DEF and netlist under `run/detail/`, and extracted SS and FF reports under `run/detail/` and `run/fast/`. The [summary](evidence/eco12/adapter/summary.json) gives a SHA-256 digest for each supporting file.

For the second layout, restore `layout/ucie_adapter_wrap_ECO12_tree.gds.gz` from [gds-eco12-adapter-tree](../engineering.html#archive/gds-eco12-adapter-tree). Its `layout/focus/` folder contains the two original endpoint reports per corner.

The following query compares extracted timing and independent DRC for all three builds. The identical version and netlist hashes identify the common RTL input. The recipe and build hashes identify each physical run.

```sql
SELECT h.build, h.version, h.netlist_sha256, h.recipe, h.build_sha256,
       x.corner, x.setup_ps, x.hold_ps, s.router_drc, s.latchup,
       s.violations, s.connected, s.in_base_die, s.signoff
FROM eng_parent_history h
JOIN eng_adapter_extraction x USING (build)
JOIN eng_adapter_stream s USING (build)
WHERE h.build IN ('eco11-adapter-syncadapter', 'eco12-adapter-tap', 'eco12-adapter-tree')
ORDER BY h.build, x.corner;
```
