# Can the host retry fix replace the read directory?

**The routed host patch corrected all 64 stale retries in the 32-plane directory test. The 900 ps timing target remains open.** Resizing one buffer fixed the 18 fast-corner slew violations. The patch preserves the outline and pin locations of [the earlier slot](DirectoryECO.md). A standalone layout still needs timing closure, physical verification and a new parent integration run before it can replace the existing master.

[ARD-03](trace/ARD-03.md) → [SOC-03](trace/SOC-03.md) → [SS-ECC](trace/SS-ECC.md) → [retry consistency](trace/IP-nand-N30.md) · [retry level](trace/IP-hbf-retry.md) · [read status](trace/IP-hbf-read_status.md)

## Which change requires new placement?

The [synchronized directory](evidence/eco12/directory/sync.json) uses the five RTL files in the [ECO11 synthesis comparison](SynthesisECO11.md). The [host-only variant](evidence/eco12/directory/host.json) changes just [hbf_rd_plane.sv](../engineering/gds/eco11/host/hbf_rd_plane.sv). The read plane now remembers a failed read that a write invalidated. A later retry of the same row must restart at level zero. The patch leaves the synchronized controller retry and writer interlock logic in place. The resulting netlist has 309 more mapped cells, so it needs its own placement, clock tree and routing.

The local working copy also changes how the controller shares the plane with writes. Its netlist differs from both of the other versions. The drive-strength experiment reuses the host netlist and its global routing checkpoint. It changes the buffer driving `net9489`, legalizes the cells and routes again. These are three RTL versions and four separate physical builds.

| Physical build and evidence | Plane SHA-256 prefix | Mapped cells | Routed cells | Routed wire (µm) |
|---|---|---:|---:|---:|
| [Synchronized](evidence/eco12/directory/sync.json) | `9fe5989e685a` | 25,617 | 33,878 | 191,454 |
| [Host patch](evidence/eco12/directory/host.json) | `29080b582932` | 25,926 | 34,216 | 195,209 |
| [Stronger buffer](evidence/eco12/directory/drive.json) | `29080b582932` | 25,926 | 34,216 | 195,271 |
| [Local diagnostic](evidence/eco12/directory/local.json) | `eba27e4db06a` | 24,840 | 33,029 | 236,653 |

The host patch and stronger-buffer trial share RTL version `rtl-efa018b2c3ecfe62` and mapped netlist `9bf877b35e50…`. Both reference the same global routing checkpoint `7ad31379ae75…`. In the second trial, `place9489` changes from BUFx10 to BUFx16f. The new DEF, routed Verilog, parasitics and GDS each have their own SHA-256. The clock, libraries and fixed pin plan stay the same. Rerouting and a different thread count can also affect timing, so the slack delta measures the whole physical trial.

## What did the gates do?

The directed checker drives the full directory through its external ports. Each test first fails a host read at level 1, then requests level 4. It observes the next NAND sense request. An invalidation of the page or its containing block should force level zero. With no invalidation, or one affecting only a different page, level 4 should reach the sense interface. All four scenarios run on each of the 32 planes.

| Routed logic | No invalidation | Same page | Same block | Other page | Unknown responses |
|---|---:|---:|---:|---:|---:|
| Synchronized | 32 / 32 | 0 / 32 | 0 / 32 | 32 / 32 | 0 |
| Host patch | 32 / 32 | 32 / 32 | 32 / 32 | 32 / 32 | 0 |
| Stronger buffer | 32 / 32 | 32 / 32 | 32 / 32 | 32 / 32 | 0 |
| Local diagnostic | 26 / 32 | 26 / 32 | 26 / 32 | 26 / 32 | 24 |

The local gate model returned an unknown bit in the requested sense level for planes 4, 6, 7, 11, 19 and 31 in every scenario. Those outcomes remain unresolved. A future check should trace initialization of the level and retry state and compare RTL and gate waveforms on those six planes.

The simulation uses the actual routed Verilog with only portless fillers and taps removed. It checks the requested row, selected plane, sense level and arrival of the fill. It uses zero-delay gates and modeled NAND responses. [KV-018](RetryECO12.md) separately exercised the same plane source on the KV260. Its one-plane diagnostic passed 512 seeds, including the 192 failures from KV-017. Those board results do not count as a hardware test of the full directory.

## Does the change affect controller-managed reads?

The [separate controller replay](evidence/eco12/directory/controller.json) turns host retry off. It uses the exact testbench and 512 seeds from the earlier directory. Each seed exercises two reads on every plane with backpressure, canceled requests and one automatic retry per read. Both the synchronized and the host-patched routed netlists completed all 32,768 modeled reads in 169,677 cycles. This workload found no regression in controller-managed retry.

Each of the eight batches matched the prior seed, status and cycle log byte for byte after excluding the simulator's final `$finish` message. The [private regression archive](../engineering.html#archive/gds-eco12-dir-regression) retains both the raw logs and the comparison files. This workload covered the original host-patched route and its synchronized control. Only the directed 128-case suite ran on the stronger-buffer and local trials.

## What still limits the clock?

The reference slot is 86.4 µm square. Each implementation fixes the 396 signal pins in place, routes signals on M2–M5 and clocks on M4–M5, and uses the original 900 ps interface budgets. The configuration sets `PL_LG=7`, `NP_Q=0` and `LAT_Q=0`. OpenROAD extracts parasitics after detailed routing. The [aligned Liberty libraries](Retiming.md) use 0.63 V at 100 °C for SS and 0.77 V at 0 °C for FF. The importer checks all ten library files by digest. A second timing calculation uses the same extracted netlist and SPEF at 3,000 ps, with the original fractional interface budgets scaled to that period.

| Build | SS setup / hold (ps) | FF setup / hold (ps) | SS / FF electrical violations | Worst setup at 3,000 ps |
|---|---:|---:|---:|---:|
| [Previous slot](../engineering.html#build/gds-slice0-fit) | −706.464 / +44.124 | −209.120 / +9.666 | 0 / 0 | +91.536 ps |
| [Synchronized](../engineering.html#build/eco12-dir-sync) | −690.153 / +46.743 | −193.692 / +10.183 | 171 / 177 | +107.848 ps |
| [Host patch](../engineering.html#build/eco12-dir-host) | −725.337 / +22.702 | −177.563 / +3.731 | 0 / 18 | +72.662 ps |
| [Stronger buffer](../engineering.html#build/eco12-dir-drive) | −715.676 / +17.386 | −177.235 / +2.022 | 0 / 0 | +82.324 ps |
| [Local diagnostic](../engineering.html#build/eco12-dir-local) | −752.375 / +39.513 | −246.059 / +5.653 | 115 / 116 | Invalid grid |

The stronger buffer improves the worst setup slack by 9.661 ps and costs 1.709 ps of fast-corner hold margin. At 3,000 ps it meets the sampled setup, hold, slew and load checks at both corners. The looser period is a sensitivity check. All four trials miss setup at 900 ps. The local diagnostic also fails physical connectivity, so its reported slack cannot support a timing decision.

The worst host setup path runs from `np_idle[7]` to `_48238_`. Its input budget consumes 558 ps of the 900 ps cycle. Three hold buffers on the input add another 316.746 ps before arbitration. Reducing their delay can hurt hold slack, which is only +3.731 ps at the fast corner. Check a registered availability decision with the read-core owner before changing interface latency. Recheck any revised protocol against the page and block invalidation cases.

**Power remains provisional.** OpenSTA reported that register activity did not converge after 50 passes. At 900 ps it printed 10.1 mW at SS and 16.6 mW at FF for the host patch. These vectorless estimates cannot establish the power budget. Repeat the analysis with representative switching traces.

## Can the GDS be used?

KLayout matched the 396 signal pin locations and the 32 VDD and 32 VSS stripes in each streamed layout against the previous master. This checks the physical boundary only. The independent connectivity check compares the GDS metal with the routed Verilog. The public ASAP7 rule check evaluates 266 rules. Its marker count includes shapes within standard cells. The wire column isolates markers on routing.

| Build | OpenROAD markers | GDS connectivity | Public rule markers | On wires |
|---|---:|---|---:|---:|
| Synchronized | 0 | Pass | 14,899 | 74 |
| Host patch | 0 | Pass | 15,488 | 88 |
| Stronger buffer | 0 | Pass | 15,464 | 64 |
| Local diagnostic | 25,714 | 258 shorted groups | 21,001 | 3,491 |

**Do not integrate the local layout.** The original local trial stopped during iteration 8 with 24,830 violations at the end of iteration 7. The previous two completed iterations removed 442 violations per iteration on average. The archive keeps the interrupted job’s complete log and return code 143. A separate run resumed its global checkpoint and stopped detailed routing at the configured limit of iteration 5. It exactly reproduced the first six iteration counts. The last router counter was 25,714 and the emitted DRC report contains 24,892 entries. Both rails failed OpenROAD connectivity checks with `PSM-0069`. Its GDS is evidence for debugging congestion only.

The stronger-buffer layout is the most useful starting point for the next physical revision. It still needs setup repair, a review of the 64 wire markers, verification of the parent timing model and top-level checks. None of these block streams carries full-chip signoff.

## Where to inspect the run

The [engineering portal](../engineering.html) links each build to its RTL and private archive. The database keeps evidence for the 900 ps decision separate from the 3,000 ps comparison. `eng_directory_status` reports the 900 ps worst corner and excludes taps and fillers from the routed cell count. `eng_directory_corner` records per-corner slack, total negative slack, endpoints, electrical violations, power warnings and paths to the archived reports.

```sql
SELECT d.build, d.label, d.mapped_cells, d.routed_cells,
       d.route_drc, d.wire_markers, d.pin_fit,
       c.corner, c.period_ps, c.setup_ps, c.hold_ps, c.electrical,
       c.power_converged, c.archive, c.spef
FROM eng_directory_status d
JOIN eng_directory_corner c USING (build)
ORDER BY d.build, c.period_ps, c.corner
```

The [synchronized](../engineering.html#archive/gds-eco12-dir-sync), [host](../engineering.html#archive/gds-eco12-dir-host), [stronger-buffer](../engineering.html#archive/gds-eco12-dir-drive) and [local](../engineering.html#archive/gds-eco12-dir-local) archives each contain the source manifest, synthesis script, mapped Verilog, physical checkpoints, applied SDC, routed DEF and Verilog, extracted SPEF, GDS and independent layout checks. `eng_directory_restart` identifies the input database and exact resumed script. `eng_directory_replay` separates known mismatches from unknown logic values for each directed scenario. `eng_directory_controller` records the separate controller-managed workload.
