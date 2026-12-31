# ECO7 assembly and open work

[Dashboard](../engineering.html#gds) · [Directory RTL and KV260](DirectoryECO.md) · [Baseline](ChannelECO.md) · [Private archive catalog](../engineering/records/archives/gds-20261231-eco7-parents.json) · [Reproduction inputs](../engineering/gds/eco7/README.md)

**The 16-channel layout is a partial engineering build.** It can be used to review placement, pin access, clock trees and the routed directory in context. It has open signal nets and unimplemented memory interiors. Timing, full-chip DRC and LVS remain open.

![ECO7 parent floorplan with the four directory locations and the upper routing coverage](eco7-stages.svg)

## What changed in the die

- The adapter wrapper, read core and data block now contain placed standard cells. They contribute 253,193 standard cells per channel, excluding macro internals. The earlier 27,377 upper-level cells remain in place. The 19,879 parent signal pins match the channel plan. All 496 planned M7 supply stripes are covered with the intended polarity. Two additional stripes are present.
- Each read core now owns the four ports, four directories and four ECC decoders that were previously placed directly in its channel. The twelve positions match their original coordinates. Every channel shares the same master, so 64 directory placements use one physical implementation.
- The [old directory interface](evidence/eco7/original.json) and the [new measurement](evidence/eco7/slot.json) match at all 396 signal pins and 64 supply stripes. The new master is [slice0-fit](../engineering.html#build/gds-slice0-fit). [KV-013](../runs/2026-12-31-slice0/README.md) exercised the same five RTL inputs with the direct status path. Its queue parameters match. It provides evidence for the directory only.
- [KLayout](evidence/eco7/assembly.json) and [gdstk](evidence/eco7/independent.json) reopened the same stream with 1,566 cell definitions and no unresolved references. The 29 SRAM types use outlines and pin geometry. They still need device layouts, characterized timing and power models.

## Parent blocks

Counts and slack are per instance. Setup and hold are the worst of SS and FF in ps. The read core and data block use congested global guides for estimates. Only the adapter has extracted parasitics.

| Parent | In the GDS | Cells after CTS | Guide overflow | Setup | Hold | Electrical violations |
|---|---|---:|---:|---:|---:|---:|
| UCIe adapter | Detailed wires | 72,694 | 0 | −1,408.284 | −176.861 | 151 |
| HBF data | Placed cells and clock tree | 116,196 | 1,711,707 | −3,335.216 | −995.118 | 5,813 |
| HBF read core | Placed cells and clock tree | 64,303 | 600,129 | −62,986.062 | −932.038 | 143,403 |

**Adapter** — The 950 ps run completed routing with zero OpenROAD detailed-router violations. Both supply grids passed connectivity checks. The separate 266-rule geometry check produced 301,739 markers, including 15,033 associated with wires and 257,296 under the latch-up rule. The cell rows need well taps. Review M4 spacing, the SS setup path from `_110823_` to `_113849_` and the hold path from `r_pl_cfg_vld`. The vectorless power estimates were 74.7 mW at SS and 89.0 mW at FF. These values have no measured workload and do not establish die power.

**Data and read** — Both blocks use a 1,000 ps clock. Four routing iterations on the exact read-core CTS checkpoint reduced overflow from 2,323,103 to 600,129. The alternative diamond placement finished at 714,379. The read guides remain too congested for detailed routing. Each of the two `nq_valid` signals reaches 2,306 terminals. See the [final guide check](evidence/eco7/search.json) and its [archive](../engineering/records/archives/gds-20261231-eco7-search.json). An alternative with 83,156 added buffers drove overflow to 6,018,208. The long read paths, modeled macro arcs and congestion make its slack useful only for debugging. Before another detailed route, distribute high-fanout control nets near their loads and reduce the crossings over the SRAM rows. Recharacterize the 86.4 µm directory and rerun timing in its parent after the placement changes.

**Units** — The provisional adapter and data scripts sorted both library families by absolute path. The first library could therefore select ns and pF instead of ps and fF. The retained adapter and data implementations load the standard cells first. Each published timing view must report 1 ps and 1 fF, write its applied SDC and match the reported worst path. The original scripts and raw measurements remain available for diagnosis. Use the [adapter and data checks](evidence/eco7/results.json) with the [later read-core check](evidence/eco7/search.json). The database selects the later read guides only after verifying the original CTS database and DEF hashes.

## What a drawn net means

The [contact check](evidence/eco7/contacts.json) compares the two ends of each straight wire against measured pin rectangles or the channel boundary. All 26,226 endpoints landed. Of 13,113 drawn nets, 9,812 have endpoints on routed blocks or the channel boundary. The other 3,301 touch at least one placed parent. Their internal paths are unfinished. The 40,895 open upper nets per channel still need routing. No new upper wire was counted for adding pin shapes.

The assembly is linked to 12 requirements as integration context. Four of those have repeat directory tests on the KV260. This release adds no full-channel FPGA claim. The die still needs the remaining PHY and band interfaces, vertical connections, SRAM interiors, end-to-end verification, top-level extraction, timing closure and full physical checks.

## Inspect or restore

Search for `gds-eco7-assembly`, `ECO7` or the stream hash in the context tool. On the [archive page](../engineering.html#archive/gds-eco7-assembly), the selected member is `hbf_base_die_ECO7_partial.gds.gz`. The dashboard builds the retrieval command for an authorized private bucket. Each object generation and member digest is recorded in the archive catalog.

```sql
SELECT requirement, revision, top, directory, routed, signoff
FROM eng_integration_scope WHERE revision='ECO7' ORDER BY requirement;

SELECT block, stage, layout_stage, std_cells, signal_pins, overflow,
       timing_basis, setup_ps, hold_ps, wire_markers, status
FROM eng_parent_status WHERE revision='ECO7' ORDER BY block;

SELECT block, corner, setup_start, setup_end, hold_start, hold_end,
       power_mw, archive, setup_report, hold_report
FROM eng_parent_corner WHERE revision='ECO7' ORDER BY block, corner;
```
