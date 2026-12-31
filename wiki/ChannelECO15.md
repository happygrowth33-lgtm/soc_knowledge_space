# ECO15 HBF channel routing

[Engineering dashboard](../engineering.html#gds) · [ECO14 baseline](ChannelECO14.md) · [Assembly archive](../engineering.html#archive/gds-eco15-assembly)

**ECO15 connects 1,372 previously open `ni_data` nets in one channel.** Routing now reaches 47,582 of 54,008 multi-terminal signal nets, or 88.10%. The [partial assembly](evidence/eco15/assembly.json) uses this channel in 16 positions. These counts describe one channel.

## Why change eight working routes?

Eight two-terminal [ECO12](ChannelECO12.md) connections ran long distances on M2, which other standard cells need to reach their first via. Moving these runs to M4 and M6 shortened their combined M2 length from 1,209.636 µm to 0.216 µm. Each replacement keeps the original net name, instance pin, boundary pin and contact coordinates. The [movement record](evidence/eco15/movement.json) lists each change.

The physical design retains 46,202 earlier routes unchanged. This revision uses the same RTL, cell placement, macro views and power network as ECO14.

## Where was pin access blocked?

The [ECO14 access survey](evidence/eco15/diagnosis.json) examined 110,166 possible landing sites on 21,672 standard-cell pins belonging to open nets. A pin was blocked if none of its candidate sites had room for an M2 via pad under the router’s spacing rules. The survey found 6,908 blocked pins on 5,537 nets. It counts a clear row separately for each pin that can reach it. The last column counts pins for which the router found a sampled escape to M3.

| ECO14 region | Cell pins | Blocked pins | Clear M2 rows across pins | Pins with an M3 escape |
|---|---:|---:|---:|---:|
| South edge, first 10 µm | 1,994 | 1,994 | 0 | 0 |
| Rest of south corridor | 2,002 | 790 | 4,211 | 1,212 |
| Read macro gap | 135 | 0 | 791 | 135 |
| Bank gaps | 1,937 | 448 | 4,948 | 1,483 |
| East edge | 3,601 | 698 | 9,405 | 2,714 |
| Link and routing corridor | 2,057 | 331 | 4,937 | 1,700 |
| North | 144 | 56 | 278 | 86 |
| Northeast | 9,802 | 2,591 | 18,933 | 7,085 |

The eight selected signals blocked M2 access for many neighboring cells. Removing them in a trial exposed at least one via landing on every cell pin for 1,884 previously blocked I/O pairs or triples. These candidates can compete for the same physical track. Only a complete routed tree that passes the contact and geometry checks contributes to the net count.

## What counts as progress?

The router wrote 1,380 trees. Eight replace existing pairs, so only 1,372 increase the connected net count. The [contact proof](evidence/eco15/contacts.json) and [routing summary](evidence/eco15/summary.json) distinguish the two.

| Measure per channel | Inserted | Retired | Net increase |
|---|---:|---:|---:|
| Two-terminal routes | 476 | 8 | 468 |
| Three-terminal routes | 904 | 0 | 904 |
| Named contacts | 3,664 | 16 | 3,648 |
| Vias | 11,680 | 32 | 11,648 |
| Wire length (µm) | 362,335.754 | 2,837.178 | 359,498.576 |

The added branches use 279 junctions on M4 and 625 on M6. The channel now has 105,639 routed endpoints. The database fields `added` and `eng_upper_pair.added` count newly connected nets. The fields `added_vias` and `wire_um` describe all inserted geometry, including replacements.

## What did the checks cover?

The DEF check reconstructs the original ECO14 file byte for byte by undoing new paths and restoring the eight old paths. A [fresh DEF read](evidence/eco15/reread.json) found no extra or missing geometry on the eleven checked layers, relative to the retained design plus the new routes. The [spacing and area checks](evidence/eco15/spacing.json) and [wire-end checks](evidence/eco15/tips.json) passed in scope. An [independent stream read](evidence/eco15/independent.json) checks both the retained ECO12 geometry and the new ECO15 layer.

## What remains open?

The [remaining inventory](evidence/eco15/residual.json) contains 3,892 two-terminal nets, 1,108 three-terminal nets and 1,426 larger nets. The largest group of unresolved pairs still connects standard cells to one another. Further work includes completing routes in unfinished parents, replacing abstract memory views, running full process design-rule checks and layout-versus-schematic comparison, extracting parasitics and closing timing. This physical change supplies no new FPGA or firmware test result.

## Trace the net and endpoint gains

Run this query against `db/soc.sqlite`. The two differences should match the reported gains of 1,372 nets and 3,648 endpoints.

```sql
SELECT u.revision, u.predecessor, u.drawn - p.drawn AS net_gain,
       u.endpoints - p.endpoints AS endpoint_gain,
       m.inserted, m.replaced, m.retired_vias, m.retired_wire_um,
       u.drawn, u.remaining, u.endpoints, u.added_vias, u.wire_um,
       u.fully_routed, u.signoff, u.archive, u.member, u.sha256,
       u.def_sha256, u.additions_sha256
FROM eng_upper_revision AS u
JOIN eng_upper_revision AS p ON p.revision = u.predecessor
JOIN eng_upper_movement AS m ON m.revision = u.revision
WHERE u.revision = 'ECO15'
```
