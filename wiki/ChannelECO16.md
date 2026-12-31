# ECO16 HBF channel routing

[Engineering dashboard](../engineering.html#gds) · [ECO15 baseline](ChannelECO15.md) · [Assembly archive](../engineering.html#archive/gds-eco16-assembly)

**ECO16 connects another 347 `ni_data` nets.** The [partial assembly](evidence/eco16/assembly.json) now has wires on 47,929 of 54,008 channel nets with two or more terminals, or 88.74%. The totals describe one channel and the layout repeats at 16 die positions.

## Why return to the south edge?

The [access survey](evidence/eco16/diagnosis.json) found that 535 of the 622 standard-cell pins still open within 10 µm of the south edge had no space for an M2 landing after ECO15. Thirteen long M2 routes from ECO12 crossed sites needed by neighboring cells. These are different from the eight routes replaced in ECO15.

The [movement record](evidence/eco16/movement.json) tracks the original and final locations for all 26 contacts on those thirteen nets. The new paths preserve the pin coordinates and shorten their combined M2 runs from 1,168.362 µm to 0.450 µm. All 47,569 other wired nets stay in place. The RTL, placement, macro views and power grid remain unchanged.

## How many new connections passed verification?

The trial exposed M2 access for 412 previously blocked candidates. Access alone cannot predict a complete route. The [contact proof](evidence/eco16/contacts.json) reconstructs 360 inserted trees. Subtracting the 13 replacements leaves 347 newly connected nets.

| Per-channel measure | Inserted | Retired | Net increase |
|---|---:|---:|---:|
| Pairs | 314 | 13 | 301 |
| Triples | 46 | 0 | 46 |
| Named endpoints | 766 | 26 | 740 |
| Vias | 2,350 | 52 | 2,298 |
| Wire length (µm) | 107,951.062 | 3,828.174 | 104,122.888 |

The [routing summary](evidence/eco16/summary.json) records eight M4 and 38 M6 junctions. All 360 I/O connections reach the original M5 boundary pins. The channel now has 106,379 routed endpoints.

## What evidence supports these counts?

Restoring the retired paths and removing the inserted routes recovers the ECO15 DEF byte for byte. The [spacing and area checks](evidence/eco16/spacing.json) and [wire-end checks](evidence/eco16/tips.json) passed within scope. A [fresh DEF read](evidence/eco16/reread.json) found no extra or missing geometry on eleven checked layers relative to the retained design plus the inserted routes. The [independent GDS read](evidence/eco16/independent.json) checks the retained ECO12 geometry after both batches of replacements.

The [remaining inventory](evidence/eco16/residual.json) contains 6,079 open nets. Of these, 1,953 connect two standard cells and 2,488 have three or more terminals. Incomplete connectivity, unfinished parent routing, abstract memory views, full process design-rule and layout-versus-schematic checks, extraction and timing closure still prevent signoff.

## Compare both replacement batches

Run this query against `db/soc.sqlite`. Only the unique gain increases the routed net count. Subtract retired vias and wire length to measure how much geometry was added overall.

```sql
SELECT u.revision, u.predecessor, m.inserted, m.replaced, m.unique_gain,
       u.drawn, u.remaining, u.endpoints,
       u.added_vias - m.retired_vias AS net_vias,
       round(u.wire_um - m.retired_wire_um, 3) AS net_wire_um,
       u.archive, u.def_sha256, m.retained_def, m.removed_sha256,
       m.movement_sha256, m.diagnosis_sha256
FROM eng_upper_revision AS u
JOIN eng_upper_movement AS m USING (revision)
WHERE u.revision IN ('ECO15', 'ECO16')
ORDER BY u.revision DESC
```
