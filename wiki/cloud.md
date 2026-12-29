# Google Cloud read directory tests

**30 December 2026 · Simulation checkpoint** · [Read retry](trace/IP-hbf-retry.md) · [Firmware status handling](trace/IP-hbf-read_status.md) · [Previous layout](../runs/2026-12-30-directory/README.md#physical-design)

The previous directory missed setup on the cancellation and fill paths. This run compares three changes against that same directory. The first registers a plane and port request together, so a late cancellation can mask it locally. The second compares the retry level in each page buffer independently. The third combines the two. No change adds a pipeline stage.

On a 32-vCPU Google Cloud worker, Vivado XSim ran eight groups of 64 seeds per change. All three matched the reference RTL on every compared cycle and returned exactly the 512 status words predicted by Verilator. Each seed visits both buffers in 32 planes. The counts below describe one replay of the same workload.

| Observation | Count |
|---|---:|
| Active cycles compared | 169,165 |
| Invalidations | 32,768 |
| Cancelled requests | 32,768 |
| Accepted requests | 32,768 |
| Retried first fills | 32,768 |
| Completed reads | 32,768 |
| Simultaneous invalidation and fill cycles | 8,312 |
| Transfer stalls | 45,785 |

XSim detected a deliberately ignored cancellation at 110 ns and a deliberately incorrect retry increment at 550 ns. Both faults were confined to temporary copies. Separately, the combined RTL passed all 120 read-path cases on 128 planes with RTL BCH decoding, using seeds 5–8.

The [previous KV260 result](../runs/2026-12-30-directory/fpga/board.log) applies to the earlier probe. This checkpoint records simulation while Vivado implementation and eight OpenROAD layouts run. The 900 ps target and the original interface budgets are unchanged.
