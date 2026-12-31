# ECO12 HBF channel routing

[Engineering dashboard](../engineering.html#gds) · [ECO11 baseline](ChannelECO11.md) · [Assembly archive](../engineering.html#archive/gds-eco12-assembly) · [Separate KV260 test](RetryECO12.md)

**ECO12 adds 6,517 two-terminal connections to each HBF channel.** OpenDB found wires on 41,061 of the 54,008 signal nets with at least two terminals. The channel remains partially routed with 12,947 open nets. All counts on this page refer to the shared channel layout used in 16 positions.

| Revision | Newly wired | Total wired | Open | Wired share |
|---|---:|---:|---:|---:|
| [ECO11](evidence/eco11/assembly.json) | 12,714 | 34,544 | 19,464 | 63.96% |
| [ECO12](evidence/eco12/assembly.json) | 6,517 | 41,061 | 12,947 | 76.03% |

## Which RTL is in this layout?

ECO12 extends the existing ECO11 channel wiring. It keeps all earlier routes, standard-cell placements, power rails and macro positions. The [assembly record](evidence/eco12/assembly.json) still identifies the routed ECO7 adapter and the ECO8 read and data parents at clock-tree synthesis. Removing the added routes restores the ECO11 DEF byte for byte. Evaluate newer RTL, parent implementations and FPGA probes using their own build records.

## Which connections changed?

The [contact proof](evidence/eco12/contacts.json) attributes 4,620 new connections to standard cells and macro pins. The two largest groups reach the data parent (2,182) and read parent (1,061). Both still require internal routing. An upper wire reaching a parent pin establishes access to that pin only.

| Connection type | Open at ECO11 | Added in ECO12 | Still open |
|---|---:|---:|---:|
| Standard cell to macro | 5,975 | 4,620 | 1,355 |
| Channel I/O to standard cell | 2,607 | 1,636 | 971 |
| Standard cell to standard cell | 2,789 | 261 | 2,528 |
| Three or more terminals | 7,602 | 0 | 7,602 |
| Macro to macro | 229 | 0 | 229 |
| Channel I/O to macro | 166 | 0 | 166 |
| Two terminals with nondefault rules | 96 | 0 | 96 |
| **Total** | **19,464** | **6,517** | **12,947** |

The [remaining net inventory](evidence/eco12/residual.json) identifies 4,843 three-terminal nets. These are the largest matching group for a follow-up routing experiment.

## What was checked?

- **Contacts.** Each of the 6,778 new M1 landings fits the named LEF pin and physical standard-cell metal. The other 6,256 endpoints match macro or I/O pins in both the routing model and separate pin records.
- **New geometry.** The [routing summary](evidence/eco12/summary.json) records 577,556.808 µm of wire on M2 through M5 and 25,849 vias. The [spacing checks](evidence/eco12/spacing.json) found no unintended overlaps or macro intrusions on nine affected layers. The [tip checks](evidence/eco12/tips.json) also passed within their stated scope.
- **Readback.** The [DEF comparison](evidence/eco12/reread.json) found no missing or extra shapes. OpenDB reported 54,035 signal nets, including 27 with fewer than two terminals. All 41,061 nets with wires have two terminals. The archived `out/odb/read.log` reports `ROUTED 0`.
- **GDS.** The [independent stream read](evidence/eco12/independent.json) checks the added rectangles, 16 channel placements and 19,879 parent signal pins. The partial stream retains 29 abstract SRAM types.

Full connectivity, process design-rule checks, layout-versus-schematic comparison, parasitic extraction and timing closure remain open. The local geometry screens provide no functional or signoff approval.

## How to reproduce the database lookup

Run this query against `db/soc.sqlite`. Each row names a partner and the number of wires added for it. The overall totals repeat across rows.

```sql
SELECT u.revision, u.predecessor, p.interface, p.added,
       u.drawn, u.remaining, u.endpoints, u.fully_routed, u.signoff,
       u.archive, u.member, u.sha256, u.def_sha256, u.additions_sha256
FROM eng_upper_revision AS u
JOIN eng_upper_pair AS p USING (revision)
WHERE u.revision = 'ECO12'
ORDER BY p.added DESC
```
