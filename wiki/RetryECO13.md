# Can the KV260 arbitrate retries across 32 planes?

**[KV-019 passed all 512 seeds](evidence/eco13/kv260.json) on the KV260.** The board matched the expected status words for 128 retry cases and 384 arbitration cases across 32,768 clocks. The test restored `k26-starter-kits`, confirmed the boot files were unchanged and removed the temporary package.

[ARD-03](trace/ARD-03.md) → [SOC-03](trace/SOC-03.md) → [SS-ECC](trace/SS-ECC.md) → [nand/N30](trace/IP-nand-N30.md) and [need/retry](trace/IP-hbf-retry.md)

## Why this image needed a new build

[KV-018](RetryECO12.md) checked one read plane after the host retry fix. KV-019 instantiates the complete quarter-channel read directory with the [one-hot sense selector](../engineering/gds/eco13/sense/hbf_rd_dir.sv). Each of its 32 planes has two slots. The checker models the array responses, block lookup, failed ECC result and transfer completion.

The FPGA and [standalone ASIC trial](DirectoryECO13.md) share the same five RTL files, including the host retry fix, and use `PL_LG=7`, `NP_Q=0` and `LAT_Q=0`. The FPGA adds a seed sequencer, an on-chip checker and a GPIO wrapper. Its own RTL version is `eco13-sense-probe`. The database links the FPGA build `kv260-sense` to the ASIC build `eco13-dir-sense` through `eng_directory_probe`. Import checks each design file against both archives and the FPGA synthesis manifest.

## Which cases ran?

Each seed resets the directory, then runs 64 clocks. The first sense establishes the previous winner at retry level 1. Four variants run on every starting plane in each group.

| Group | What happens next | Seeds | Simulated senses | Fixed-priority errors detected |
|---|---|---:|---:|---:|
| 0 | Request level 4 after a failed read | 128 | 256 | 0 |
| 1 | Four planes compete | 128 | 640 | 12 |
| 2 | Six planes compete | 128 | 896 | 40 |
| 3 | Eight planes compete | 128 | 1,152 | 112 |
| **Total** | | **512** | **2,944** | **164** |

Group 0 repeats the 128 directed cases from the ASIC trial. The directory restarts at level 0 when a write invalidates the target page or its block. It retains level 4 when no write occurs or only a different page in the block is invalidated.

Groups 1 through 3 queue the competing requests in reverse priority order. The probe releases all eligible planes together at clock 39. The first sense appears at clock 40, followed by another every two clocks. For example, seed `15a3` starts on plane 3 and then selects 5, 9, 13, 17, 21, 25, 29 and 1. A fixed-priority implementation would serve plane 1 first.

A separate Verilator experiment held the priority pointer at zero. The checker flagged all 164 cases in which that change altered service order, with no other failures. Only the simulation used the modified selector.

## What firmware can observe

The host sends the seed and reset over GPIO. A completed run returns a 32-bit status word. Bit 31 indicates completion. Bits 25–22 report drain, transfer, sense and admission errors. Bits 21–15 count the 64 clocks. Bits 14–0 contain a signature folded from the sense and transfer buses.

The [512 expected words](evidence/eco13/xsim.log) include 507 distinct values. Compare the entire ordered sequence of seed and status pairs. A matching signature alone cannot reconstruct the bus trace. The [board log](evidence/eco13/board.log) records each returned word and the firmware restoration.

Verilator, both XSim runs and a separate round-robin model agreed on all 512 status words and 2,944 simulated sense events. A passive Verilator monitor observed all 2,944 internal request masks and one-hot grants. The board exports the status words only.

## Implementation and limits

The [first implementation](evidence/eco13/initial.json) met the 100 MHz timing target with one DSP in the checker's row generator. Vivado raised three pipeline warnings on that multiplier, `DPIP-2`, `DPOP-3` and `DPOP-4`. The [initial manifest](evidence/eco13/initial.sha256) and [archive](../engineering.html#archive/gds-eco13-fpga-dsp) identify this unused image. The next build changed only the synthesis option `-max_dsp 0`. It used the same seven RTL files and the same simulation checker.

| Complete FPGA image | Setup slack | Hold slack | CLB LUTs | CLB registers | DRC warnings | Route errors | Board |
|---|---:|---:|---:|---:|---:|---:|---|
| `kv260-sense-dsp` | +2.427 ns | +0.015 ns | 6,147 | 4,235 | 3 | 0 | Unused |
| [`kv260-sense`](evidence/eco13/fpga.json) | +3.570 ns | +0.019 ns | 6,186 | 4,235 | 0 | 0 | KV-019 |

Mapping the stimulus to logic used 39 more LUTs, removed the three warnings and increased setup slack by 1.143 ns. The register count stayed the same.

The [ASIC trial](DirectoryECO13.md) still misses its 900 ps setup budget by 824.374 ps at SS and 221.870 ps at FF. These FPGA checks provide functional evidence for the tested host retry and arbitration paths. Physical NAND behavior, device-managed retries, payload integrity, full-chip integration and ASIC timing signoff remain open.

The [private archive index](../engineering.html#archive/gds-eco13-fpga) tracks `fpga/monitor/grants.log`, `fpga/events.log`, `fpga/seeds.jsonl`, `fpga/negative.log`, the routed checkpoint and the original reports. The [package manifest](../engineering/records/board/kv260-sense.sha256) binds the image, driver and expected vectors to the [board receipt](evidence/eco13/kv260.json).
