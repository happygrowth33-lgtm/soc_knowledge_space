# RX events, HBF directory and channel routing

[Current HBF layout](#revised-channel-pin-plan) · [Previous P0 runs](P0.md) · [RTL, interface and result hashes](evidence/eco5/sim.json) · [Board coverage](FPGA.md)

## RTL comparison · 31 December 2026

The receiver has a 1,000 ps period. The read directory has a 900 ps period. Each candidate keeps its parent's port budgets and request latency. We kept the reviewed RTL intact and synthesized each change in a separate directory. The workstation ran Yosys with Slang and Verilator. A 32-vCPU Google Cloud worker in Seoul ran XSim, Vivado and OpenROAD.

| Change | Reference | What the tests checked |
|---|---|---|
| `evt512` and `evtwide` compute the sequence event from partial CRC groups with 512-bit and 1,024-bit chunks | `rx512` and the frozen RX trace | Both simulators agreed on eight seeds of 4,096 cycles each. Tests exercise numbered and plain traffic, pauses, cancellation, retries and corrupt frames. |
| `duoq` holds a pair of registered transfer selects per plane and reduces the address mux in groups of four | `tileq` with NP_Q and LAT_Q enabled | All 512 status words matched. The 32,768 modeled completions included both FIFO and bypass requests. |
| `tagq` also carries partial plane decodes through the FIFO | Same queued reference | All eight 64-case logs matched byte for byte across Verilator, XSim and the reference. Each directory run recorded 45,273 stalls. |

The directory simulation counts 170,257 active cycles. A hardware counter can include an additional start cycle per case. These are directed regressions. They do not establish equivalence on all inputs.

## Physical boundary

The synthesized `hbf_base_die_ch` has 13,735 standard cells, 9 macro instances and 9,418 top-level signal bits. Slang required `--allow-use-before-declare` for the existing declaration order. The channel uses the project floorplan and pin windows. Six layouts supplied 25,462 physical signal pins. The adapter wrapper, read core and data block supplied 19,879 planned pins. The nine timing models are estimates. The RX and directory candidates sit **inside** two of those missing implementations. A successful block run cannot close a channel path through a planning model.

## KV260 revB · 100 MHz

| Board evidence | Setup / hold in ns | Routed nets | Measured result |
|---|---:|---:|---|
| [KV-007 · duoq](../runs/2026-12-31-duoq/README.md) | +2.945 / +0.016 | 11,388 | 512 matching seeds, 32,768 completions in 170,769 cycles |
| [KV-008 · tagq](../runs/2026-12-31-tagq/README.md) | +3.383 / +0.016 | 11,753 | 512 matching seeds, 32,768 completions in 170,769 cycles |

Each image had zero Vivado DRC violations. The runner verified the starter firmware, boot files and temporary package cleanup after each test. Both builds exercise `NAND-BW-02`, `nand/N29`, `need/read_status` and `need/retry` using modeled NAND responses. They repeat coverage on two new RTL versions. Neither directory image contains the RX, analog PHY or a real flash array.

## KV260 receiver · 50 MHz

[KV-009](../runs/2026-12-31-evtbnd/README.md) used the same receiver RTL as the 12 `evtbnd` layouts. This was one physical run. It compared all 2,075 outputs across 512 cycles. The eight normal traces matched. All eight deliberate flips in the expected final `ev_seq` bit triggered a mismatch. Vivado reported 17,221 routable nets, all routed, zero DRC violations, +14.276 ns setup and +0.013 ns hold. The board returned to the starter image with the boot tree unchanged.

The five receiver evidence links cover `UCIE-HDR`, `UCIE-CRC`, `UCIE-CANCEL`, `ucie/1014` and `ucie/999_2`. Three had no prior board test. **12 of 262** requirements now have some board evidence. The scenario does not qualify a physical link or release an ASIC layout. [Hardware log](../runs/2026-12-31-evtbnd/fpga/board.log) · [Coverage and limitations](FPGA.md) · [Private archive](../engineering/records/archives/gds-20261231-rx-board.json)

## Revised channel pin plan

The current partial layout connects **13,113 of 54,008** upper signal nets per channel. OpenDB still reports an incomplete route. All 7,133 additions touch planned pins. The 1,879 wires between physical endpoints are unchanged, including their net names and endpoints. Full-die timing, DRC and LVS remain open.

![Adapter terminals before and after the pin changes and actual wire counts](channel-pins.svg)

We froze the post-CTS DEF. The adapter's 4,118 top terminals already occupied the correct set of locations, but only 150 names faced the matching signal. At x = 103.6085 µm, 1,024 of the original terminal pairs lie on opposite sides of a vertical line. Moving 3,968 names to their matching locations avoids the horizontal detour. This counts endpoint pairs, not routed crossings. The second adjustment moves 2,148 planned adapter pins facing the link and 1,267 read-core pins facing the route block. No RTL, hard block terminal, channel port or power rail moves.

| Plan | Planned pin changes | Wires in DEF | Wires to planned pins | Nets still open |
|---|---:|---:|---:|---:|
| Original control | 0 | 5,980 | 4,101 | 48,028 |
| Adapter top only | 3,968 | 9,810 | 7,931 | 44,198 |
| Three interfaces, selected | 7,383 | 13,113 | 11,234 | 40,895 |

The selected layout contains 952 M4 and 12,161 M5 wires, totalling 100,145.484 µm per channel. Removing the route clauses reproduces the original DEF byte for byte. OpenDB returned the same net names. KLayout checked the signal rectangles after DEF import and again after streamout. An independent gdstk read found 16 channels, 128 pin-chain placements, all 9,418 upper signal labels and no unresolved references. The earlier child layouts remain in place. These edits do not add the missing adapter wrapper, read core, data block, memory devices, odd band, analog circuits, vertical connections or PHY.

An [independent endpoint audit](../engineering/records/channel-contacts.json) checked both ends of every DEF segment against the measured block pins, the revised LEFs and the original channel ports. All 26,226 ends land on their named pin centers. The 13,113 wires split into 1,879 between measured block terminals, 6,308 between measured and planned terminals, 3,978 between planned terminals and channel ports, and 948 between two planned terminals. The pair counts are available in `eng_channel_contacts`. This check cannot establish connectivity inside a missing macro.

### How much did congestion change?

These are **global routing experiments** on the same 54,008 nets. Each row uses a separate set of guides. The die GDS contains only the checked straight wires above.

| Plan | Highest layer | Iteration setting | Overflow | Estimated setup / hold in ps | Electrical violations |
|---|---|---:|---:|---:|---:|
| Control | M7 | 1 | 600,174 | -4552.405 / -4001.589 | 3,996 |
| Adapter top | M7 | 1 | 255,297 | -4552.405 / -4001.589 | 3,532 |
| Three interfaces | M7 | 1 | 255,297 | -4552.405 / -4001.589 | 3,532 |
| Three interfaces | M8 | 1 | 207,576 | -4552.381 / -3985.457 | 3,444 |
| Three interfaces | M7 | 6 | 98,522 | -4552.179 / -4243.889 | 4,175 |
| Three interfaces | M8 | 6 | 90,400 | -4552.463 / -4151.062 | 3,991 |
| Three interfaces | M7 | 10 | 77,746 | -4552.450 / -4421.714 | 4,145 |
| Three interfaces | M8 | 20 | 48,784 | -7549.955 / -4722.019 | 4,398 |

The [extended trials](../engineering/records/channel-iterations.json) changed special clock routing rules. M7 ran 10 iterations and relaxed nondefault rules on seven nets. M8 started 55 iterations in three batches of 15, 20 and 20, relaxing rules on 16 nets. Its lower overflow came with worse estimated timing. The [separate M7 attempt](../engineering/records/channel-stopped.json) at the 20-iteration setting restarted four times. We stopped it after 88 iterations had started and the router had disabled nondefault rules on 12 clock nets. It has no final result. The [archive](../engineering/records/archives/gds-20261231-eco6-final.json) keeps its log outside the completed measurements.

The adapter-top edit alone reduced the M6 overflow from 321,760 to 16,498 in one iteration. Total overflow fell by 57.5%. The two other changes increased straight connections but did not improve that first overflow result. M8 competes with top-level power distribution. Its use here is exploratory. Guide-based delays use estimated macro models. In the six-iteration M7 trial, the worst reported setup path began at `cold` and the worst hold path at `r_pl_cfg[2]`. Both need a clock-domain and interface review.

[Pin-by-pin changes](../engineering/gds/eco6/mapping.csv) · [Reproduction steps](../engineering/gds/eco6/README.md) · [Results and hashes](../engineering/records/channel-pins.json) · [New archive receipts](../engineering/records/archives/gds-20261231-eco6.json)

### Check the interface clocks separately

The global router reports above use the placement flow's I/O model. We reopened both six-iteration databases and applied the project's SS setting to the estimated paths. The RDI clock uses the reported adapter clock arrival plus 566 ps inside the adapter. Neither recheck closes timing.

| Layer limit | Adapter edge in ps | RDI clock in ps | Setup / hold in ps | Worst hold path |
|---|---:|---:|---:|---|
| M7 | 3,194.529 | 3,760.529 | −4,552.179 / −1,372.685 | `_22395_` to `_22166_` |
| M8 | 3,054.822 | 3,620.822 | −4,552.463 / −1,660.703 | `u_adapter` to `_24694_` |

For M7, `cold` arrives at 5,508.884 ps. This includes the 5,500 ps reference input delay and 8.884 ps of interconnect. The cross-domain max-delay rule allows 1,000 ps, reduced to 956.706 ps by setup time. Even a zero-delay wire would fail. Review the transfer protocol, synchronizer mapping and the reference point for the delay with the interface owner. The router logged zero matches for the synchronizer name filter. That observation calls for checking the flattened net names. It cannot establish whether the design has synchronizers. We kept the original rules and added no timing exceptions.

For the SS evidence, query `eng_channel_ss` and restore `run/facing/channel/estimate/` or `run/wide/channel/estimate/` from `gds-eco6-channel`. Both results use estimated parasitics and planning models. See [the replay script](../engineering/gds/eco6/corner.tcl).

## Earlier HBF base die · first partial route

KLayout and gdstk reopened the 10,975 × 16,000 µm base die with all 16 channel instances, 288 existing child placements and 128 pin-chain sites. Each channel gained 27,377 standard cells including clock and repair buffers. All 1,254 cell definitions resolved. The 21 RAM abstracts still have no device geometry.

The first comparison found 4,765 M5 sites without matching terminals. Checking the **name at each location** raised the mismatch count to 6,862. All 1,152 M8 power rails also missed the inherited grid. We used the die's pin map and corrected the grid offset and power polarity. The new DEF has zero name, site or rail mismatches. KLayout measured zero missing area on both layers.

A separate routing pass selected facing pairs of terminals, avoided existing wires and cuts, and drew 952 M4 and 5,028 M5 connections. All 5,980 segments survived DEF and GDS readback. Of these, 4,101 touch a planned macro pin. The DEF contains 54,035 signal-net records, including 27 with fewer than two terminals.

The full-channel router produced guides for 54,008 nets. With the corrected boundaries, M2–M7 routing reported 600,174 units of overflow. A separate M8 experiment reported 457,384. M8 use would need a top-level power review. Both layouts are congested. Only the checked straight connections are present as upper signal metal in this die assembly.

[Assembly and missing functions](evidence/eco5/assembly.json) · [Independent readback](evidence/eco5/independent.json) · [Port and supply comparison](evidence/eco5/boundaries.json)

OpenDB confirmed that 54,008 signal nets have at least two terminals. It found a wire on exactly the same 5,980 names as the DEF reader, leaving **48,028 nets without a wire per channel**. The direct wires total 44,857.152 µm. The separate all-net routing attempt accumulated 2,023,637 provisional violations at 30% of its first pass. We stopped it and kept its [log receipt](../engineering/records/archives/gds-20261231-eco5-channel.json). This is an intermediate router count. It cannot serve as the DRC count of the partial die. The [five routing trials](evidence/eco5/routes.json) record their own congestion and estimated timing.

## RX timing closure at 1,000 ps

The first CRC change reduced the deficit to 25.136 ps. The remaining path still ran from a sequence register to `ev_seq`. Two further changes replaced the wraparound distance calculation. One compares the high and low parts separately. The other, `evtbnd`, keeps the first number outside the 127-entry acceptance window and advances it only on `take`. Both predicates agreed with the old calculation on all 65,280 combinations of an 8-bit received value and a legal expected number from 1 through 255. This checks the comparison function. Verilator and XSim also compared the sequential design to the previous trace.

The `evtbnd-edge` route had +12.921 ps setup slack. It failed hold by 5.972 ps on `r_pl_data[369]`. After a repair at one D pin, the router changed the short paths from inputs 936, 46 and 416. We added delay cells at a small group of D pins and ran placement, routing and extraction again from the same pre-route database. [The hold ECO](../engineering/gds/eco5/bank.py) records the affected cells. The constraints and external latency stayed fixed.

| RX build | Functional cells | Worst setup / hold (ps) | Estimated SS / FF power (mW) | OpenROAD DRC | KLayout markers (wires) |
|---|---:|---:|---:|---:|---:|
| [bank](../engineering.html#build/gds-evtbnd-bank) | 28,876 | +8.300 / +7.568 | 8.39 / 14.00 | 0 | 5,072 (210) |
| [row](../engineering.html#build/gds-evtbnd-row) | 28,879 | +9.031 / +6.405 | 8.39 / 13.90 | 0 | 5,100 (238) |
| [bank4](../engineering.html#build/gds-evtbnd-bank4) | 28,877 | +2.841 / +7.351 | 8.39 / 14.00 | 0 | 5,066 (204) |

Use **bank** for further physical review. It has the largest minimum slack across both checks, 7.568 ps. These are extracted ASAP7 RVT block results at SS (0.63 V, 100 °C) and FF (0.77 V, 0 °C). None of the three had slew or capacitance violations. Power is vectorless. Cell counts exclude fill and taps. The independent geometry checks still report violations, so release remains blocked.

## Directory result at 900 ps

| Build | Functional cells | Worst setup / hold (ps) | Worst setup endpoint | Matching FPGA design |
|---|---:|---:|---|---|
| [duoq-base](../engineering.html#build/gds-duoq-base) | 34,354 | −446.177 / +5.299 | `xf_lvl[2]` | KV-007 |
| [duoq-near](../engineering.html#build/gds-duoq-near) | 35,177 | −481.373 / +10.731 | `sn_row[1]` | KV-007 |
| [tagq-base](../engineering.html#build/gds-tagq-base) | 35,910 | −473.185 / +7.040 | `sn_row[5]` | KV-008 |
| [tagq-near](../engineering.html#build/gds-tagq-near) | 36,914 | −514.994 / +6.503 | `sn_row[5]` | KV-008 |

For `duoq-base`, the required time at `xf_lvl[2]` is 380 ps. The 900 ps period allows 495 ps for the downstream interface and 25 ps for clock uncertainty. The launch clock arrives at 217.800 ps. The flip-flop and data path add 608.377 ps, so the output arrives at 826.177 ps. That leaves a 446.177 ps deficit. The other three runs also need their outputs by 380 ps. Their critical `sn_row` bits arrive between 853.185 and 894.994 ps. See `route/ss/setup.rpt` for each build in the [layout catalog](../engineering/records/archives/gds-20261231-eco5.json).

Keep `tileq-base` as the comparison point. Its setup slack is −409.993 ps and its hold slack is −0.148 ps. The two new RTL versions removed the hold deficit in these routes but made setup worse. Neither passed the sampled periods through 1,500 ps. A single-plane transfer change still leaves the sense and level paths exposed. The next design review should cover all three output muxes together and check the external timing budget before adding a pipeline stage. Any latency change needs a revised interface contract.

[Block records](gds.csv) · [FPGA archive](../engineering/records/archives/gds-20261231-eco5-board.json) · [Layout archive](../engineering/records/archives/gds-20261231-eco5.json) · [Channel archive](../engineering/records/archives/gds-20261231-eco5-channel.json)


## How to verify the results

The [physical database](../db/soc.sqlite) links nine RX and directory requirements from the new ECOs and three existing channel allocations (`NAND-BW-03`, `need/channels` and `need/rate`). These are twelve context links. The board tests have a narrower scope. Search `hbf_base_die_ch` or `gds-eco6-channel` to see the partial layout and the routing trials.

- `eng_p0` with `campaign='ECO5'` contains the 26 block runs. The 260 period checks in `eng_gds_sweep` use the same ODB and extracted SPEF as their respective targets. A relaxed period never overwrites target timing.
- Eighteen RX netlists passed XSim replay of eight 4,096-cycle traces with 2,075 pins checked per cycle. The two base directory netlists passed Icarus replay of all 512 status words. The four early clock variants and two near-directory layouts have no netlist replay. See `eng_p0_path` for the endpoints and `eng_p0_power` for both corners.
- `eng_channel_layout` records the partial GDS separately from the 98 block layouts. `eng_channel_grt` stores estimated timing from the global guides. `eng_channel_scope` links the twelve requirements to the layout. The new RX and directory candidates were tested separately and have not replaced the older blocks in this hierarchy.
- Restore `gds-eco6-channel` member `run/facing/channel/detailDirect/hbf_base_die_detailDirect.gds.gz` using the [private archive procedure](Engineering.md#restore-one-file). The retrieved file matched the original byte for byte. The [raw signal list](../engineering/records/archives/gds-20261231-eco6.json) is indexed as `run/facing/channel/detailDirect/wires.json`. The preceding `gds-eco5-channel` object remains available under its own digest.
- `eng_channel_pin_eco` compares the three partial DEF files. `eng_channel_overflow` gives layer totals for eight global experiments. The [SQL examples](../db/engineering_queries.sql) include both tables.
