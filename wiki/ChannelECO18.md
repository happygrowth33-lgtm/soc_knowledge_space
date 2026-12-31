# ECO18 HBF channel routing

[Engineering dashboard](../engineering.html#gds) · [ECO17 baseline](ChannelECO17.md) · [Assembly archive](../engineering.html#archive/gds-eco18-assembly)

**ECO18 connects 343 more standard-cell pairs to the read and data macros.** The [partial assembly](evidence/eco18/assembly.json) reaches 48,874 of 54,008 multi-terminal channel nets, or 90.49%. Another 5,134 nets remain open. These counts describe one channel, repeated at 16 positions on the die.

## Which connections changed?

The [ECO17 access survey](evidence/eco18/diagnosis.json) found 979 unresolved cell-to-macro pairs. Of those, 767 lacked a clear M2 landing on the cell side. Fourteen ECO12 routes crossed the rows needed by many other cells. The router replaced seven at the read macro and seven at the data macro while keeping the same named pins and coordinates at both ends.

The [movement record](evidence/eco18/movement.json) shows how the combined M2 length of these fourteen routes fell from 914.166 µm to 0.486 µm. The other 48,517 wired nets remain in place. The [contact proof](evidence/eco18/contacts.json) counts each restored pair separately from newly routed nets.

| Macro | Inserted routes | Replacements | New connections | Remaining open pairs |
|---|---:|---:|---:|---:|
| Read | 158 | 7 | 151 | 211 |
| Data | 199 | 7 | 192 | 179 |
| **Total for both** | **357** | **14** | **343** | **390** |

The remaining-pair column follows the [per-macro inventory](evidence/eco18/residual.json), which includes pairs with nondefault routing rules. The channel-wide inventory keeps those rules in a separate group.

## What did routing and verification establish?

The [routing summary](evidence/eco18/summary.json) covers 177 M3 macro contacts and 180 M5 macro contacts. For 91 M3 contacts the router found a direct M4 crossing. For the other 86 it used an M6 bridge. All 357 routes retain their cell-side M1 contact within the named pin. There are no new boundary I/O contacts.

| Measure | Inserted | Retired | Net increase |
|---|---:|---:|---:|
| Endpoints | 714 | 28 | 686 |
| Vias | 2,098 | 56 | 2,042 |
| Wire length (µm) | 107,155.669 | 2,347.662 | 104,808.007 |

Restoring the old paths and removing new ones recovers the ECO17 DEF byte for byte. The [spacing and area checks](evidence/eco18/spacing.json), [wire-end checks](evidence/eco18/tips.json) and [fresh DEF read](evidence/eco18/reread.json) agree on the checked geometry. The [independent GDS read](evidence/eco18/independent.json) verifies the changed overlay and the remaining ECO12 shapes.

These routes reach pins on the read and data parent views. Internal parent routing remains unfinished. This revision keeps the RTL, placement and power grid unchanged. Full connectivity, memory view replacement, process design-rule checks, layout-versus-schematic comparison, extraction and timing closure remain open.

## Trace the per-macro gains

The query returns one row for each macro in `db/soc.sqlite`. The two interface gains sum to 343. Both rows share the same revision totals.

```sql
SELECT p.interface, p.added AS new_connections, m.inserted, m.replaced,
       m.unique_gain, u.drawn, u.remaining, u.endpoints,
       u.archive, u.member, u.sha256, u.def_sha256,
       m.removed_sha256, m.movement_sha256, m.diagnosis_sha256
FROM eng_upper_revision AS u
JOIN eng_upper_pair AS p USING (revision)
JOIN eng_upper_movement AS m USING (revision)
WHERE u.revision = 'ECO18'
ORDER BY p.interface
```
