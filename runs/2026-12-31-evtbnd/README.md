# KV-009 · RX event window on the KV260

The KV260 revB ran the `evtbnd` receiver at 50 MHz. Its adapter package and receiver RTL match all 12 ASIC routes with that source version, including [the balanced bank layout](../../engineering.html#build/gds-evtbnd-bank). They share one hardware run. The FPGA design uses a diagnostic wrapper and local stimulus memory. It never exercises the UCIe PHY.

## What the board checked

The [diagnostic](fpga/probe.sv) reads the first 64 frames of each of eight frozen reference traces. These are the same traces used for post-route replay. Each memory row holds 2,054 input bits and 2,075 expected output bits. The comparator checks the complete output vector on every valid cycle, including data, cancel, sequence, ACK and error events. A sticky mismatch bit records a failure. GPIO returns that bit, completion, the checked count, the number of accepted flits and the sequence-error count. The [host checker](fpga/test_probe.c) reads those values and resets between sequences.

Across 512 normal cycles the eight sequences produced 156 accepted payloads and 21 sequence errors. Reference vectors also contain 64 CRC or framing events and 145 cancel assertions. All eight normal status words matched. For the negative control, the wrapper flips the expected `ev_seq` bit on the final frame in each sequence. All eight comparisons detected the change. These controls test the comparator. They do not add independent traffic cases.

[Verilator](verilator.log) · [Google Cloud XSim](xsim.log) · [Board log and restoration](fpga/board.log) · [ROM and source hashes](fpga/inputs.sha256) · [Package manifest](fpga/MANIFEST)

## Implementation and limits

Vivado 2022.2 routed all 17,221 routable nets. The diagnostic used 6,443 LUTs, 7,500 registers and 57.5 block RAM tiles, including the test harness and AXI control logic. Setup slack was +14.276 ns and hold slack was +0.013 ns. The DRC report lists zero violations. The board returned to the starter firmware. The boot hash stayed unchanged and the temporary package was removed.

[Routing](fpga/route.rpt) · [Timing](fpga/timing.rpt) · [Utilization](fpga/utilization.rpt) · [DRC](fpga/drc.rpt) · [Private archive](../../engineering/records/archives/gds-20261231-rx-board.json)

Use this evidence for the five linked receiver scenarios only. It does not prove ASIC timing, end-to-end ordering, cancellation at AXI, full CRC coverage, PHY interoperability or conformance to the entire UCIe specification.
