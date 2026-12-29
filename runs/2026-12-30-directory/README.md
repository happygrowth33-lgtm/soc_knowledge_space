# Read directory timing experiment

**30 December 2026 · Simulation complete for the selector comparison** · [Original timing failure](../2026-12-29-retry/README.md#physical-design) · [Directory requirement](../../wiki/trace/IP-nand-N30.md) · [RTL change](directory.patch) · [File hashes](SHA256SUMS)

## What changed

The previous transfer output `xf_row[8]` missed its 900 ps budget by 822.380 ps at the slow corner. One binary grant selected among 64 page buffers. The revised directory registers a one-hot grant alongside each check, sense and transfer tag. A column of row or stage bits is masked and reduced in parallel. When the consumer stalls, the selected buffer must stay the same. The FIFO head takes priority over the immediate grant. The port protocol and cycle count are unchanged.

## Simulation

The [comparison bench](fpga/compare_tb.sv) drives the old and revised directories from the same signals. It compares the grant, contents of each valid row and retry level, lookup result, per-plane state and read status on every active cycle. Each seed visits both buffers of each of 32 planes. This test exercises grants and synthetic flash responses. The independent read path tests also instantiate the RTL BCH decoder.

| Test | Configuration | Recorded outcome |
|---|---|---|
| [Google Cloud XSim](sim/xsim.log) | Vivado 2022.2, 64 seeds | 4,096 completions, 12,418 compared cycles |
| [Local Verilator](sim/verilator.log) | Verilator 5.054, 64 seeds | All 64 status words and cycle counts matched XSim |
| [Full read path](sim/read.log) | PL_LG=7, 128 planes | 30 of 30 tests passed |
| [Page moves](sim/move.log) | PL_LG=4, BLK_LG=4, STAGES=4 | 9 of 9 tests passed |

Of the transfers, 1,984 came from the queue and 2,112 bypassed it. Consumers stalled for 3,966 transfer cycles. The initial monitors differed by one counted cycle per reset because the test changed reset on the sampling edge. Moving stimulus off that edge aligned the counts without changing the design. The [source hashes](sim/sources.sha256) cover the comparison and the inputs staged for Vivado.

## Implementation in progress

The KV260 build and OpenROAD detailed route are running on Google Cloud. No timing or physical board outcome is claimed at this checkpoint. The existing [physical review](../../wiki/retests.md#physical-design) still refers to the previous revision.

## Reproduce

Apply [the prerequisite patch](../2026-12-29-retry/design.patch) to [design revision 6dd5fda](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/tree/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2), then apply [directory.patch](directory.patch). Copy the [FPGA sources](fpga/) into `fpga/kv260/directory/` in that checkout. From the checkout root, run the following in a Vivado environment. Set `BOARD_REPO` to the directory containing the K26 board definitions for FPGA implementation.

```sh
bash fpga/kv260/directory/stage.sh "$PWD/build/dir-stage"
(cd build/dir-stage && bash ../../fpga/kv260/directory/run.sh)
python tb/hbf/run.py read PL_LG=7
python tb/hbf_top/run.py move PL_LG=4 BLK_LG=4 LB_W=2 STAGES=4
```

Use the [same ASIC flow](../2026-12-29-retry/asap7/run.sh) as the previous directory with `hbf_rd_dir 20`. Compare [mapped input hashes](asap7/inputs.sha256) before interpreting a new result.
