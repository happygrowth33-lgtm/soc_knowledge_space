# Google Cloud verification and KV260 results

**30 December 2026** · [FPGA by requirement](FPGA.md) · [Detailed run report](../runs/2026-12-30-cloud/README.md) · [Open the local dashboard](../index.html#fpga/need/retry)

## What passed on hardware

Vivado built the combined RTL for the K26 at 100 MHz on Google Cloud. A physical KV260 revB ran the test using modeled flash responses. [All 512 status words](../runs/2026-12-30-cloud/fpga/board.log) matched the simulations. The board completed 32,768 reads across 32 planes and two buffers per plane. The diagnostic image was removed, the starter image was restored and the boot files were unchanged.

| Requirement | Scope | What the probe checked | Follow-up |
|---|---|---|---|
| [need/retry](trace/V-hbf-retry.md) | Scenario | A failed first fill advances exactly one retry level and the next succeeds. | Check the full error and exhaustion policy against flash. |
| [nand/N29](trace/V-nand-N29.md) | Scenario | A cancellation suppresses the offer. The correct buffer retries and stops on success. | Exercise the maximum retry level and terminal failure. |
| [NAND-BW-02](trace/V-NAND-BW-02.md) | Component | Per-plane arbitration and stable requests during stalls. | Measure bandwidth and bus ownership on physical NAND. |
| [need/read_status](trace/V-hbf-read_status.md) | Component | The directory returns the expected level and error fields in `g2_info`. | Compare the full host response, payload and uncorrectable error reports. |

Five additional IPs have [earlier physical evidence](FPGA.md). The host retry probe covered [nand/N30](trace/V-nand-N30.md) and [NAND-ECC-03](trace/V-NAND-ECC-03.md). The link probe covered parts of [need/ucie](trace/V-hbf-ucie.md), [ucie/1014](trace/V-ucie-1014.md) and [UCIE-CRC](trace/V-UCIE-CRC.md). The remaining 253 IPs have no KV260 result in this ledger. These observations apply to the listed revisions and scopes. The formal review and the V8 retest queue remain separate.

## Parallel runs

The worker used 32 vCPUs. A [30-second sample](../runs/2026-12-30-cloud/cloud/cpu.csv) during parallel operation showed 86.9% CPU busy time. After results were copied back and checked, the temporary work directory was removed. The VM was stopped and restored to its original four-vCPU configuration.

| Where | Work | Result |
|---|---|---|
| Google Cloud XSim | [Three RTL variants](../runs/2026-12-30-cloud/sim/xsim.log), compared with the prior implementation | 512 seeds each. Two deliberately introduced faults were caught. |
| Local Verilator | [Directory replay](../runs/2026-12-30-cloud/sim/verilator.log) and [128-plane regression](../runs/2026-12-30-cloud/sim/read.log) | All 512 status words matched. 120 of 120 regression checks passed. |
| Google Cloud Vivado | [Implementation](../runs/2026-12-30-cloud/fpga/timing.rpt) | Setup +3.756 ns, hold +0.020 ns, no routing or DRC errors. |
| Google Cloud OpenROAD | [Twelve routes at two corners each](../runs/2026-12-30-cloud/README.md#comparing-the-routes) | The selected layout passes hold, electrical and routing checks. Setup remains open at both corners. |
| Google Cloud Icarus | [Zero-delay replay](../runs/2026-12-30-cloud/sim/local_both_gate.log) | All twelve routed netlists matched the same 512 seeds in 96 batches. |

## ASIC timing remains open

At 900 ps the selected `local_both` layout misses setup by [618.850 ps at SS](../runs/2026-12-30-cloud/asap7/local_both/ss/route.log) and [158.997 ps at FF](../runs/2026-12-30-cloud/asap7/local_both/ff/route.log). The [fixed-layout sweep](../runs/2026-12-30-cloud/asap7/local_both/period.jsonl) still fails at 2,525 ps and passes both corners at 2,550 ps. The I/O budgets scale with the clock period. This experiment does not establish a product clock frequency. The next timing work should focus on the plane status inputs and their I/O timing contract.
