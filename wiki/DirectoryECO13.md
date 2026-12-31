# Did one-hot arbitration improve the read directory?

**Keep the [ECO12 stronger-buffer route](DirectoryECO12.md) as the physical reference.** The one-hot selector preserved every checked response and reduced total negative slack, but the worst 900 ps setup path got 99.037 ps slower than the host control. The new layout also misses setup by 26.374 ps at 3,000 ps. This experiment is a standalone candidate. The working design checkout and parent GDS remain unchanged.

[ARD-03](trace/ARD-03.md) → [SOC-03](trace/SOC-03.md) → [SS-ECC](trace/SS-ECC.md) → [retry consistency](trace/IP-nand-N30.md) · [retry level](trace/IP-hbf-retry.md) · [read status](trace/IP-hbf-read_status.md)

## What changed in RTL?

The host control's worst path began at `np_idle[7]`, the availability signal from a NAND plane. The directory used the round-robin result twice. It encoded the selected plane as a binary index and decoded that index to update individual planes. A predecoded question would address the later cancellation input `lr_void`, a different path.

The [candidate source](../engineering/gds/eco13/sense/hbf_rd_dir.sv) changes only the sense selector. It keeps a one-hot grant for plane updates and converts it to binary at the outgoing tag register. The round-robin order and number of clock cycles are unchanged. The [patch](../engineering/gds/eco13/sense/sense.patch) retains the host-retry fix from ECO12. The plane, HBF package, FIFO and shared arbiter files are identical to the host control.

| Measure | [Host control](../engineering.html#build/eco12-dir-host) | [One-hot trial](../engineering.html#build/eco13-dir-sense) |
|---|---:|---:|
| RTL version | `rtl-efa018b2c3ecfe62` | `rtl-f81dbebc6da400d4` |
| Mapped netlist SHA-256 prefix | `9bf877b35e50` | `f380433113b5` |
| Mapped cells | 25,926 | 26,187 |
| Routed cells without taps or fillers | 34,216 | 34,779 |
| Design area (µm²) | 3,742 | 3,835 |
| Routed wire (µm) | 195,209 | 195,153 |

The netlist changed, so OpenROAD started again from the floorplan and ran placement, clock tree synthesis, global routing, timing repair, detailed routing and extraction. Both builds use the same 86.4 µm square slot, fixed ports, 900 ps interface budgets and aligned SS and FF libraries. The new run used six routing threads and the control used three. Timing differences describe these physical runs and include placement and routing variation.

## What did verification cover?

The [selector comparison](../engineering/gds/eco13/sense/miter.sv) checks the old and new round-robin transition for arbitrary requests, priority masks, entry selections, stall state and reset. Yosys proved that a model with 98 binary inputs produces the same valid flag, accepted grant, next priority mask and tag on acceptance. An idle selector can have a different internal index. The proof covers the selector transition only.

| Check | RTL with assertions | Routed logic |
|---|---:|---:|
| Host retry after a failed read | 128 / 128 | 128 / 128 |
| Controller-managed retry | 512 / 512 seeds | 512 / 512 seeds |
| Modeled reads | 32,768 | 32,768 |
| Simulated cycles | 169,677 | 169,677 |

The 128 directed checks span 32 planes and four invalidation scenarios. Every observed level matched and none contained unknown bits. The controller workload reused the original vectors and checked each seed, status word and cycle count. Verilator enabled a shadow of the original arbiter for RTL assertions. Icarus checked zero-delay logic from the physical netlist after omitting only portless fillers and taps. [KV-018](RetryECO12.md) covers the shared read plane. [KV-019](RetryECO13.md) subsequently exercised this arbiter on the board with modeled NAND responses. Its FPGA image passed 512 status checks. The ASIC timing below still applies to the standalone layout.

## Where did timing move?

OpenROAD re-read the original host database and extracted parasitics for a matched input comparison. The same checks ran on the one-hot layout. All figures below are setup slack in picoseconds at 900 ps. Each port group reports its worst path across that group.

| Input | Host SS | One-hot SS | Host FF | One-hot FF |
|---|---:|---:|---:|---:|
| All `np_idle` | −725.337 | −824.374 | −177.563 | −221.870 |
| Original worst bit `np_idle[7]` | −725.337 | −744.359 | −177.563 | −186.620 |
| `np_data` | −521.724 | −606.725 | −72.121 | −121.150 |
| `wr_busy` | −474.404 | −763.974 | −55.471 | −194.694 |
| `lr_void` | −544.733 | −424.258 | −113.984 | −40.193 |

The slowest path moved from `np_idle[7]` to `np_idle[6]`. Even the original bit lost 19.022 ps at SS. The new critical path already spends 558 ps on input delay and 274.605 ps on three hold buffers before the input buffer and arbitration logic. The next timing experiment should test whether availability can be registered earlier while preserving the scheduling contract. Any extra cycle requires a read-core latency review.

SS total negative setup slack improved from −1,075,400 to −895,622.875 ps. At FF it improved from −82,213.070 to −63,728.559 ps. Worst hold slack stayed positive at +49.527 ps for SS and +7.324 ps for FF. The 3,000 ps sensitivity check produced −26.374 ps SS and +375.502 ps FF setup slack with the same parasitics.

## Physical status and evidence

The GDS fits all 396 signal pins and all 64 supply stripes of the reference slot. Both supply grids passed and the custom connectivity check found no faults. OpenROAD reported zero detailed routing, slew and capacitance violations. The separate public ASAP7 rule check reported 15,457 markers, including 58 on routed wires. Timing and physical signoff remain open.

The 900 ps power reports read 10.4 mW at SS and 17.1 mW at FF. Activity propagation failed to converge at both corners. Treat these vectorless figures as provisional.

The [evidence summary](evidence/eco13/directory/sense.json) and [archive record](../engineering.html#archive/gds-eco13-dir-sense) identify the exact sources, verification logs, checkpoint hashes, input-path reports and GDS. The table `eng_directory_equivalence` links the selector proof and RTL checks to the host control. `eng_directory_replay` and `eng_directory_controller` keep the two gate workloads separate.

```sql
SELECT build, corner, port_group, startpoint, endpoint, setup_ps, archive, report
FROM eng_directory_input_path
WHERE archive = 'gds-eco13-dir-sense'
ORDER BY port_group, corner, build
```
