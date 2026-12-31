# ECO17 HBF channel routing

[Engineering dashboard](../engineering.html#gds) · [ECO16 baseline](ChannelECO16.md) · [Assembly archive](../engineering.html#archive/gds-eco17-assembly)

**ECO17 connects 602 more nets between standard cells while retaining every route from ECO16.** The [partial assembly](evidence/eco17/assembly.json) reaches 48,531 of 54,008 channel nets with two or more terminals, or 89.86%. The 16 channel positions share this layout. All counts below are per channel.

| Revision | Routed nets | Open nets | Connected endpoints |
|---|---:|---:|---:|
| [ECO16](evidence/eco16/contacts.json) | 47,929 | 6,079 | 106,379 |
| [ECO17](evidence/eco17/contacts.json) | 48,531 | 5,477 | 107,948 |
| Change | +602 | −602 | +1,569 |

## How did the router reach more cells?

Some pins already had room for their first via, but direct routes ran into occupied tracks or macro boundaries. The [routing summary](evidence/eco17/summary.json) records four ways the router connected those pins.

| Route | New nets | How it works |
|---|---:|---|
| Single M6 bridge | 397 | Reach a shared horizontal track through separate M5 columns. |
| Two M6 arms | 95 | Connect two separate M6 tracks through an intervening M5 column. |
| Wider M5 search | 76 | Search farther along M3 for M4 branches that can reach the same M5 column. |
| Shared M6 trunk | 34 | Find a common M6 track and check all branches for conflicts. |

The new routes include 472 pairs, 81 triples and 49 larger groups with up to 17 terminals. All land on standard cells. There are no new macro or channel I/O contacts. The placement, power network, RTL and earlier routing remain unchanged.

## What passed?

The [contact proof](evidence/eco17/contacts.json) verifies 1,569 named cell pins against the LEF and GDS masters. The new paths contain 365 junctions, 7,823 vias and 167,395.276 µm of wire. Removing the new paths restores the original ECO16 DEF byte for byte.

The [spacing and area checks](evidence/eco17/spacing.json) and [wire-end checks](evidence/eco17/tips.json) passed in scope. A [fresh DEF read](evidence/eco17/reread.json) checked the resulting geometry across eleven layers. The [independent GDS read](evidence/eco17/independent.json) checks the added rectangles and die hierarchy.

## What remains open?

The [remaining inventory](evidence/eco17/residual.json) has 2,358 nets with three or more terminals. The open pairs include 1,481 between cells, 979 between a cell and a macro, 229 between macros, 168 between I/O and a cell, 166 between I/O and a macro and 96 with nondefault routing rules.

The next physical experiment should target blocked via access near the read and data macro boundaries. Full routing, replacement of abstract memory views, process design-rule checks, layout-versus-schematic comparison, extraction and timing closure remain open. This physical revision adds no FPGA or firmware verification result.

## Trace the route and check the prior revision

Run this query against `db/soc.sqlite`. The previous GDS hash must match the input hash recorded for ECO17.

```sql
SELECT u.revision, u.predecessor, u.base = p.sha256 AS prior_stream_matches,
       u.added, u.drawn, u.remaining, u.endpoints,
       u.endpoints - p.endpoints AS new_contacts,
       u.added_vias, u.wire_um, u.fully_routed, u.signoff,
       u.archive, u.member, u.sha256, u.def_sha256, u.additions_sha256
FROM eng_upper_revision AS u
JOIN eng_upper_revision AS p ON p.revision = u.predecessor
WHERE u.revision = 'ECO17'
```
