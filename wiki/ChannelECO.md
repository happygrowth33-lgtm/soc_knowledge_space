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
