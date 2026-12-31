# ECO11 channel routing and partial GDS

[Engineering dashboard](../engineering.html#gds) · [ECO10 baseline](ParentECO10.md) · [Assembly archive](../engineering.html#archive/gds-eco11-assembly) · [Separate KV260 test](RetryECO11.md)

**Each HBF channel now has wires on 34,544 of 54,008 upper-level signal nets with at least two terminals. Another 19,464 remain open.** The 16 channels share one layout. All signal counts and wire lengths below refer to one channel.

| Revision | Newly wired | Total wired | Open | Wired share |
|---|---:|---:|---:|---:|
| [ECO10](evidence/eco10/assembly.json) | 8,717 | 21,830 | 32,178 | 40.42% |
| [ECO11](evidence/eco11/assembly.json) | 12,714 | 34,544 | 19,464 | 63.96% |

## Did a change to RTL trigger this routing pass?

This pass used the existing ECO10 channel DEF. It kept the cell placements, power grid, earlier routes and parent blocks. The [assembly record](evidence/eco11/assembly.json) identifies the routed ECO7 adapter and the ECO8 read and data blocks at clock-tree synthesis. The new wiring connects pairs of standard cells on the upper channel. Removing the added route annotations restores the original DEF byte for byte.

The ECO11 label identifies a physical revision. Check the [rebuild guide](ParentCI.md) and the parent input hashes before applying these results to another RTL checkout. A separate synthesis or FPGA run in the same batch has its own source identity and acceptance criteria.

## What was checked?

- **Pin access.** All 25,428 new M1 via pads fit inside both the named LEF pins and the metal polygons of the placed GDS library cells. The [contact record](evidence/eco11/contacts.json) links the original DEF, library and technology files by SHA-256.
- **Routing.** The [channel summary](evidence/eco11/summary.json) records 607 straight M2 connections, 11,701 three-segment connections and 406 five-segment connections using M2 and M3. Together they add 529,322.796 µm of wire, 25,428 VIA12 cuts and 25,026 VIA23 cuts.
- **Geometry.** The [DEF reread](evidence/eco11/reread.json) found no missing or extra metal or cuts across the five affected layers. The [18 nm spacing check](evidence/eco11/spacing.json), [projected edge check](evidence/eco11/projection.json) and [tip and corner checks](evidence/eco11/tips.json) reported zero violations within their scopes.
- **Connectivity.** OpenDB read 54,035 signal nets. Of these, 54,008 have at least two terminals. All 34,544 wired nets have exactly two terminals. Their names match the routed DEF entries. The archive contains the name list in `out/odb/drawn.txt` and the incomplete routing result `ROUTED 0` in `out/odb/read.log`.
- **Stream readback.** KLayout compared the written geometry with the added shapes. An [independent gdstk read](evidence/eco11/independent.json) checked the hierarchy, 16 channel references, new rectangles and 19,879 parent signal pins. The stream still contains 29 abstract SRAM types.

## What remains open?

The [remaining net inventory](evidence/eco11/residual.json) separates two-terminal nets that use nondefault rules from ordinary pairs.

| Connection type | Open nets |
|---|---:|
| Three or more terminals | 7,602 |
| Standard cell to macro | 5,975 |
| Standard cell to standard cell | 2,789 |
| Channel I/O to standard cell | 2,607 |
| Macro to macro | 229 |
| Channel I/O to macro | 166 |
| Two terminals with nondefault rules | 96 |
| **Total** | **19,464** |

The largest standard-cell to macro groups involve `u_dat` (2,569) and `u_rd` (1,440). Their pin access is a useful next routing target. The partial GDS still requires complete connectivity, detailed routing of unfinished parents, full design-rule and layout-versus-schematic checks, parasitic extraction and timing closure. The geometric checks above carry no functional or signoff approval.

## How to trace this revision

Run this query against `db/soc.sqlite`. The archive member points to the compressed GDS. The DEF and additions hashes identify the exact channel input for readback and the incremental geometry.

```sql
SELECT u.revision, u.predecessor, u.archive, u.member, u.sha256,
       u.def_sha256, u.additions_sha256, u.drawn, u.remaining,
       u.added_vias, u.wire_um, u.fully_routed, u.signoff,
       p.interface, p.added
FROM eng_upper_revision AS u
JOIN eng_upper_pair AS p USING (revision)
WHERE u.revision = 'ECO11'
```
