# KV-007 · duoq queued read directory on KV260

The revB board ran at 100 MHz with PL_LG=7, BLK_LG=10 and NP_Q=LAT_Q=1. All 512 seeds matched [XSim](xsim.log) and [Verilator](verilator.log) for 32,768 modeled reads over 170,769 board cycles. The [hardware log](fpga/board.log) records restoration of the starter image, an unchanged boot tree and removal of the temporary package.

The [inputs](fpga/inputs.sha256) and [payload](fpga/MANIFEST) bind the bitstream to the test. See [routing](fpga/route.rpt), [timing](fpga/timing.rpt), [utilization](fpga/utilization.rpt) and [DRC](fpga/drc.rpt). The test exercises NAND-BW-02, nand/N29, need/read_status and need/retry with modeled flash. It cannot establish NAND pin timing, sustained bandwidth, the ASIC clock target or full-chip operation.

[Compare variants and review scope](../../wiki/ChannelECO.md)
