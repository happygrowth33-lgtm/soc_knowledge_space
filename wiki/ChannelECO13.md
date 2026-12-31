# ECO13 three-terminal HBF channel routing

[Engineering dashboard](../engineering.html#gds) · [ECO12 baseline](ChannelECO12.md) · [Assembly archive](../engineering.html#archive/gds-eco13-assembly)

**ECO13 adds 2,429 three-terminal nets to the HBF channel.** Wiring now covers 43,490 of 54,008 upper-level signal nets with two or more terminals. Another 10,518 remain open. The figures describe one channel layout, reused in 16 positions.

| Revision | Two-terminal nets wired | Three-terminal nets wired | Terminals reached | Open nets | Wired share |
|---|---:|---:|---:|---:|---:|
| [ECO12](evidence/eco12/contacts.json) | 41,061 | 0 | 82,122 | 12,947 | 76.03% |
| [ECO13](evidence/eco13/contacts.json) | 41,061 | 2,429 | 89,409 | 10,518 | 80.53% |

## What changed in this revision?

The pass kept all ECO12 placements and routes. The [assembly record](evidence/eco13/assembly.json) retains the routed ECO7 adapter and the ECO8 read and data parents at clock-tree synthesis. The new connections join three standard-cell pins on 2,179 nets. Another 131 nets join two cell pins to a channel I/O pin. The final 119 join two cell pins to a macro pin.

Each new net has a single branch point. Most routes use an M3 trunk with horizontal branches. When nearby metal blocks that path, a horizontal trunk on M4 or M2 joins three vertical branches. The [routing summary](evidence/eco13/summary.json) counts 2,126 junctions on M3, 302 on M4 and one on M2. The added wire length is 75,152.371 µm with 15,417 vias.

## How was every branch checked?

1. The [contact proof](evidence/eco13/contacts.json) reconstructs one graph per new net from the emitted DEF. Each graph must be connected, contain no cycle and have exactly three leaves and one junction. The check covered 31,084 vertices and 28,655 edges. Each graph contributes one more vertex than edge.
2. All 7,287 leaves match the named terminals. The checks covered 7,037 landings on M1 against the LEF and physical library, plus 250 macro and I/O contacts against separate pin records.
3. The [spacing checks](evidence/eco13/spacing.json) and [wire-end checks](evidence/eco13/tips.json) reported no violations in scope. The [DEF reread](evidence/eco13/reread.json) compared the original geometry plus the new shapes with a fresh import across nine layers. Removing the new routes restores the ECO12 DEF byte for byte.
4. OpenDB counts wired nets by terminal count. The archived `out/odb/read.log` records the two-terminal and three-terminal totals separately. The [independent GDS readback](evidence/eco13/independent.json) checks the added rectangles, parent pins and 16 channel placements.

## What remains open?

The [remaining net inventory](evidence/eco13/residual.json) lists 5,345 two-terminal nets, 2,414 three-terminal nets and 2,759 nets with four or more terminals. The partial stream still requires routing inside the unfinished parents, replacement of abstract SRAM views, full connectivity, design-rule and layout-versus-schematic checks, parasitic extraction and timing closure.

## How to trace the added endpoints

Run this query against `db/soc.sqlite`. Subtract the predecessor's endpoint count to recover the number of newly contacted pins. Each new net in this revision reaches three pins.

```sql
SELECT now.revision, now.predecessor, now.added,
       now.endpoints - prior.endpoints AS new_endpoints,
       now.drawn, now.remaining, now.fully_routed, now.signoff,
       now.archive, now.member, now.sha256, now.def_sha256, now.additions_sha256
FROM eng_upper_revision AS now
JOIN eng_upper_revision AS prior ON prior.revision = now.predecessor
WHERE now.revision = 'ECO13'
```
