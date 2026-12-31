# RX events, HBF directory and channel routing

[Previous P0 runs](P0.md) · [RTL, interface and result hashes](evidence/eco5/sim.json) · [Board coverage](FPGA.md)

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

Each image had zero Vivado DRC violations. The runner verified the starter firmware, boot files and temporary package cleanup after each test. Both builds exercise `NAND-BW-02`, `nand/N29`, `need/read_status` and `need/retry` using modeled NAND responses. They repeat coverage on two new RTL versions. The number of distinct requirements with some board evidence remains nine out of 262. Neither test contains the RX, analog PHY or a real flash array.

## HBF base die · partial channel routing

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

Keep `tileq-base` as the comparison point. Its setup slack is −409.993 ps and its hold slack is −0.148 ps. The two new RTL versions removed the hold deficit in these routes but made setup worse. Neither passed the sampled periods through 1,500 ps. A single-plane transfer change still leaves the sense and level paths exposed. The next design review should cover all three output muxes together and check the external timing budget before adding a pipeline stage. Any latency change needs a revised interface contract.

[Block records](gds.csv) · [FPGA archive](../engineering/records/archives/gds-20261231-eco5-board.json) · [Layout archive](../engineering/records/archives/gds-20261231-eco5.json) · [Channel archive](../engineering/records/archives/gds-20261231-eco5-channel.json)


## How to verify the results

The [physical database](../db/soc.sqlite) links nine RX and directory requirements from the new ECOs and three existing channel allocations (`NAND-BW-03`, `need/channels` and `need/rate`). These are twelve context links. The board tests have a narrower scope. Search `hbf_base_die_ch` or `gds-eco5-channel` to see the partial layout and the routing trials.

- `eng_p0` with `campaign='ECO5'` contains the 26 block runs. The 260 period checks in `eng_gds_sweep` use the same ODB and extracted SPEF as their respective targets. A relaxed period never overwrites target timing.
- Eighteen RX netlists passed XSim replay of eight 4,096-cycle traces with 2,075 pins checked per cycle. The two base directory netlists passed Icarus replay of all 512 status words. The four early clock variants and two near-directory layouts have no netlist replay. See `eng_p0_path` for the endpoints and `eng_p0_power` for both corners.
- `eng_channel_layout` records the partial GDS separately from the 98 block layouts. `eng_channel_grt` stores estimated timing from the global guides. `eng_channel_scope` links the twelve requirements to the layout. The new RX and directory candidates were tested separately and have not replaced the older blocks in this hierarchy.
- Restore `gds-eco5-channel` member `run/detailDirect/hbf_base_die_detailDirect.gds.gz` using the [private archive procedure](Engineering.md#restore-one-file). The retrieved file matched the original byte for byte. The [raw signal list](../engineering/records/archives/gds-20261231-eco5-channel.json) is indexed as `run/detailDirect/wires.json`.
