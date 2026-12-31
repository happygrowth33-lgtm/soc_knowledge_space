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

A separate routing pass selected facing pairs of terminals, avoided existing wires and cuts, and drew 952 M4 and 5,028 M5 connections. All 5,980 segments survived DEF and GDS readback. Of these, 4,101 touch a planned macro pin. The 54,035 signal-net records include nets without a two-terminal connection. A count of drawn segments therefore cannot establish electrical completion.

The full-channel router produced guides for 54,008 nets. With the corrected boundaries, M2–M7 routing reported 600,174 units of overflow. A separate M8 experiment reported 457,384. M8 use would need a top-level power review. Both layouts are congested. Only the checked straight connections are present as upper signal metal in this die assembly.

[Assembly and missing functions](evidence/eco5/assembly.json) · [Independent readback](evidence/eco5/independent.json) · [Port and supply comparison](evidence/eco5/boundaries.json)
