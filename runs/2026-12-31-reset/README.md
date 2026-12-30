# KV260 reset candidate · 31 December 2026

**K26-RESET passed on a KV260 revB.** The 100 MHz diagnostic shell drove two buffers on each of 32 planes. Each of 512 seeds initiated 64 reads and forced one retry per read. The board completed 32,768 reads. The 512 returned status words agree with [Verilator](verilator.log), [XSim](xsim.log) and the earlier stress reference. The simulated NAND response limits the claim to the directory. The trial does not establish physical NAND behavior or full-channel acceptance.

[Job KV-003](../../engineering/records/jobs/KV-003/job.json) · [Hardware log](fpga/board.log) · [Source hashes](fpga/inputs.sha256) · [Board package hashes](fpga/MANIFEST) · [Requirement map](../../wiki/FPGA.md) · [ASIC results](../../wiki/Closure.md)

| Vivado 2022.2 · xck26-sfvc784-2LV-c | Observed |
|---|---|
| [Resource use](fpga/utilization.rpt) | 7,276 CLB LUTs and 4,786 registers |
| [Routing](fpga/route.rpt) | 10,923 of 10,923 routable nets |
| [Setup and hold](fpga/timing.rpt) | +3.658 ns and +0.011 ns |
| [DRC](fpga/drc.rpt) | 0 violations |

The hardware counts 169,677 cycles from the returned status words. RTL comparison counts 169,165 cycles before the final sample of each seed. Both methods report the same words. After the test, the runner restored the starter firmware, verified unchanged boot files and removed the temporary package. The original failed build attempt used an incomplete file list. The corrected implementation used the five inputs listed in the manifest and the probe wrapper. Only that package was loaded.

Two scenarios cover `need/retry` and `nand/N29`. Component observations cover `need/read_status` and `NAND-BW-02`. This repeats earlier coverage with the reset candidate. Host-visible payload, exhausted retries, physical voltage levels and sustained bandwidth still need independent checks. The [archive](../../engineering/records/archives/gds-20261231-followup.json) stores implementation checkpoints, the bitstream, reports and simulation shards under `gds-fpga-reset`.
