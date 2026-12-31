# ECO14 HBF channel routing

[Engineering dashboard](../engineering.html#gds) · [ECO13 baseline](ChannelECO13.md) · [Assembly archive](../engineering.html#archive/gds-eco14-assembly)

**The channel now has wires on 46,210 of 54,008 signal nets with at least two terminals.** The remaining 7,798 nets keep routing open. The same layout appears in 16 channel positions. The counts below describe one channel.

| Revision | Added nets | Total wired | Terminals reached | Open nets | Wired share |
|---|---:|---:|---:|---:|---:|
| [ECO13](evidence/eco13/contacts.json) | 2,429 | 43,490 | 89,409 | 10,518 | 80.53% |
| [ECO14](evidence/eco14/contacts.json) | 2,720 | 46,210 | 101,991 | 7,798 | 85.56% |

## What changed?

ECO14 adds trees with two to eighteen terminals. The strongest gain came from using M5 trunks across widely separated rows. The [routing summary](evidence/eco14/summary.json) attributes 1,279 nets to that method, 779 to shared M3 trunks, 593 to horizontal branches and 69 to M6 bridges. I/O pins still land on M5.

The [assembly record](evidence/eco14/assembly.json) keeps the ECO13 floorplan, power grid and earlier routes. The routed ECO7 adapter and the ECO8 read and data parents at clock-tree synthesis remain in place. This physical revision adds no new RTL to the assembly.

## How many endpoints did the new routes reach?

| Terminals per net | Added nets | Added endpoints |
|---|---:|---:|
| 2 | 985 | 1,970 |
| 3 | 402 | 1,206 |
| 4–6 | 759 | 3,656 |
| 7–12 | 490 | 4,582 |
| 13–18 | 84 | 1,168 |
| **Total** | **2,720** | **12,582** |

The [contact proof](evidence/eco14/contacts.json) reconstructs each graph from the DEF. A tree with *k* terminals must have *k* named leaves and *k − 2* three-way junctions. The checks found 7,142 junctions, 67,105 vertices and 64,385 edges. The difference between vertices and edges equals the number of connected trees.

The added endpoints include 12,143 M1 landings on standard cells, 403 macro pins and 36 channel I/O pins. Reaching a macro pin alone cannot establish the route inside that macro.

## What was verified?

The new geometry includes 254,625.328 µm of wire and 33,333 vias. The [spacing and area checks](evidence/eco14/spacing.json) and [wire-end checks](evidence/eco14/tips.json) reported no violations in scope. A [fresh DEF import](evidence/eco14/reread.json) matched the expected geometry on all eleven metal and cut layers. Removing the new routes restores the ECO13 DEF byte for byte. The [independent stream read](evidence/eco14/independent.json) checks the added GDS rectangles and hierarchy.

The [remaining inventory](evidence/eco14/residual.json) contains 4,360 two-terminal nets, 2,012 three-terminal nets and 1,426 larger nets. The two-terminal group includes 96 nets with nondefault routing rules. Full connectivity, routing inside unfinished parents, replacement of abstract memory views, process design-rule checks, layout-versus-schematic comparison, extraction and timing closure remain open.

## How to trace the physical revision

Run this query against `db/soc.sqlite`. The new endpoint count comes from the measured terminal count of each added tree.

```sql
SELECT u.revision, u.predecessor, u.added, u.drawn, u.remaining,
       u.endpoints, u.endpoints - p.endpoints AS added_endpoints,
       u.added_vias, u.wire_um, u.fully_routed, u.signoff,
       u.archive, u.member, u.sha256, u.def_sha256, u.additions_sha256
FROM eng_upper_revision AS u
JOIN eng_upper_revision AS p ON p.revision = u.predecessor
WHERE u.revision = 'ECO14'
```
