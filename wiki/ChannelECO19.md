# ECO19 HBF channel routing

[Engineering dashboard](../engineering.html#gds) · [ECO18 baseline](ChannelECO18.md) · [Assembly archive](../engineering.html#archive/gds-eco19-assembly)

**ECO19 connects 205 more standard-cell nets.** The [partial assembly](evidence/eco19/assembly.json) now has wires on 49,079 of the 54,008 channel nets with two or more terminals, or 90.87%. There are 4,929 open nets per channel. The same layout appears at 16 positions on the die.

## Why change the routes from ECO11?

The [pin-access survey](evidence/eco19/diagnosis.json) found that 3,269 of the 5,134 nets still open after ECO18 had at least one cell pin without a clear M2 landing. The router selected 80 earlier cell pairs whose horizontal M2 wires crossed sites needed by nearby pins.

Each replacement preserves the named pins, both M1 coordinates and the original M3 column. Two short M2 connections lead into M3 and M4 branches, which join that column farther from the two pins. The [movement record](evidence/eco19/movement.json) shows that combined M2 length on the selected nets fell from 1,828.863 µm to 18.711 µm. The remaining 48,794 wired nets retain their original paths.

The survey estimated that removing these 80 routes could expose M2 access for 452 blocked nets. That estimate counts access opportunities. A routed connection must also reach its destination on unoccupied tracks and pass the contact and geometry checks.

## What counts as a new connection?

The [routing summary](evidence/eco19/summary.json) records 285 inserted trees. Eighty replace existing pairs, leaving 205 newly connected nets. There are no new macro or boundary I/O connections.

| Per-channel measure | Inserted | Retired | Net increase |
|---|---:|---:|---:|
| Two-terminal routes | 171 | 80 | 91 |
| Three-terminal routes | 46 | 0 | 46 |
| Larger routes | 68 | 0 | 68 |
| Named endpoints | 944 | 160 | 784 |
| Vias | 3,286 | 320 | 2,966 |
| Wire length (µm) | 25,389.987 | 3,608.937 | 21,781.050 |

## What did the checks cover?

The [contact proof](evidence/eco19/contacts.json) reconstructs 285 trees with 374 junctions and verifies the M1 landings against named LEF pins and GDS masters. These changes bring the total to 109,418 routed endpoints per channel. Reversing the edits restores the ECO18 DEF byte for byte.

The [spacing and area checks](evidence/eco19/spacing.json) and [wire-end checks](evidence/eco19/tips.json) passed in scope. A [fresh DEF read](evidence/eco19/reread.json) found no extra or missing geometry on the eleven checked layers. The [independent GDS read](evidence/eco19/independent.json) compares both the retained ECO11 shapes and the ECO19 additions. The RTL, placement and power network remain unchanged.

## What remains open?

The [remaining inventory](evidence/eco19/residual.json) contains 2,685 pairs and 2,244 nets with three or more terminals. The largest pair groups are 1,390 between cells and 636 between a cell and a macro. Full connectivity, parent routing, replacement of abstract memory views, process design-rule checks, layout-versus-schematic comparison, extraction and timing closure remain open. This revision adds no new FPGA or firmware verification result.

## Trace the change in the database

The stored unique gain should equal the difference between the two cumulative routed-net counts. The endpoint gain excludes the 160 endpoints on replaced pairs.

```sql
SELECT u.revision, u.predecessor, m.inserted, m.replaced, m.unique_gain,
       u.drawn - p.drawn AS net_gain, u.endpoints - p.endpoints AS endpoint_gain,
       u.drawn, u.remaining, u.endpoints,
       u.added_vias - m.retired_vias AS net_vias,
       round(u.wire_um - m.retired_wire_um, 3) AS net_wire_um,
       u.fully_routed, u.signoff, u.archive, u.member, u.sha256,
       u.def_sha256, m.removed_sha256, m.movement_sha256, m.diagnosis_sha256
FROM eng_upper_revision AS u
JOIN eng_upper_revision AS p ON p.revision = u.predecessor
JOIN eng_upper_movement AS m ON m.revision = u.revision
WHERE u.revision = 'ECO19'
```
