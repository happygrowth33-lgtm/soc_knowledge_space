# KV-010 · Captured grant payloads with queued plane status

The KV260 revB completed 32,768 modeled reads for 512 seeds in 170,769 board cycles. Each first fill failed on purpose. The probe checked the buffer identity, the incremented retry level and the successful second fill. The [board log](fpga/board.log) confirms firmware restoration, unchanged boot contents and removal of the diagnostic.

The design uses PL_LG=7, BLK_LG=10 and NP_Q=LAT_Q=1. Compare [Verilator](verilator.log) and [XSim](xsim.log) against the [frozen comparison](../2026-12-31-tileq/README.md). Each status word counts the start edge once. The aggregate simulator line counts only active cycles.

Vivado routed 11,798 nets at 100 MHz with setup slack +3.211 ns, hold slack +0.019 ns and zero reported DRC violations. The result applies to this directory configuration and the modeled flash responses. It cannot establish ASIC timing, flash voltage margins, PHY behavior or end-to-end data throughput.

[Design and evidence](../../wiki/DirectoryECO.md) · [Inputs](fpga/inputs.sha256) · [Package hashes](fpga/MANIFEST) · [Timing](fpga/timing.rpt) · [Routes](fpga/route.rpt) · [Utilization](fpga/utilization.rpt) · [DRC](fpga/drc.rpt) · [Raw archive](../../engineering/records/archives/gds-20261231-eco7-board.json)
