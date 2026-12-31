# What happens to a host retry after a write?

**[KV-016 passed on KV260](evidence/eco10/kv260.json).** The board matched all 512 expected status words across 32,768 clocks. The [board log](evidence/eco10/board.log) records restoration of `k26-starter-kits` to operating state, the unchanged boot file and removal of the temporary package.

**Firmware should restart at level zero after a write to the page or its erase block.** The read plane can recognize a stale retry while it remembers the failed row. Once two new allocations have replaced both row tags, firmware must supply the correct level. The plane has no record of the old failure at that point.

[ARD-03](trace/ARD-03.md) → [SOC-03](trace/SOC-03.md) → [SS-ECC](trace/SS-ECC.md) → [nand/N30](trace/IP-nand-N30.md) and [need/retry](trace/IP-hbf-retry.md)

The [HBF 0.7.0 source](../raw/hbf.pdf#page=19) and [read retry review](trace/V-hbf-retry.md) give the requirement context. The two-slot behavior below follows this project's [read plane RTL](../engineering/gds/eco10/hbf_rd_plane.sv). The [ECO9 regression](ParentECO9.md) exposed a checker that forgot the younger page too early. KV-016 exercises the same boundary in the plane itself.

## Eight cases on one plane

The [probe](../engineering/gds/eco10/probe.sv) fills both slots with two pages in the same block. A is older. B starts at retry level 1, 2, 3 or 4 and fails unless the case specifies success. The final command requests B at the next level unless the case specifies the same level. C and D belong to other blocks.

| Case | Invalidation | New pages before B | Expected level for B | Why |
|---|---|---|---|---|
| 0 | Block containing A and B | None | 0 | Both failed tags remain. |
| 1 | Block containing A and B | C | 0 | C reuses the older slot. B still has its failed tag. |
| 2 | Block containing A and B | C, then D | Requested | Both tags are gone. |
| 3 | Page B | None | 0 | The later request for B follows a write to B. |
| 4 | Page A | None | Requested | B is unaffected. |
| 5 | A different block | None | Requested | B is unaffected. |
| 6 | Page B after a successful B read | None | Requested | B has no failed retry to cancel. |
| 7 | Page B, same level requested | None | Original | Only an advance in level triggers the restart. |

Each case runs 64 times, with 16 seeds per starting level. The 512 seeds drive 32,768 clocks, including 1,728 modeled sense requests. The expected trace has 192 restarts at level zero. The probe checks request timing, the selected slot, row, retry level, fill status and failure flag. Each seed produces a 32-bit word with a completion flag, fault mask, clock count and a 15-bit signature over sensed rows and levels.

## Reading a diagnostic result

These GPIO fields exist only in the KV-016 diagnostic image. The Linux test writes the seed in control bits 15–0 with bit 17 set. It checks for a zero status word, clears bit 17 and waits for completion. The seed's low three bits select the case. Add one to bits 4–3 to obtain the starting level.

| Status bits | Meaning |
|---|---|
| 31 | Set when the test finishes. |
| 25 | A busy, occupancy, held, fill or error flag differed from the expected value. |
| 24 | The sensed row or retry level was wrong. |
| 23 | A lookup, sense or transfer request used the wrong cycle or slot. |
| 22 | The plane failed to allocate the expected miss. |
| 21–15 | Completed clock count. Expect 64. |
| 14–0 | Compare against the signature for this seed in the [XSim trace](evidence/eco10/xsim.log). |

Match the seed and full status word in order. Two different seeds can produce the same signature.

## What the tests establish

The [Verilator testbench](../engineering/gds/eco10/check.sv), [XSim](evidence/eco10/xsim.log) and an independent Python model agreed on all 512 status words. In [three additional Verilator runs](evidence/eco10/negative.log), suppressing the restart caused 192 expected mismatches. Dropping the younger failed tag caused 64. Restarting without checking the previous failure and level caused 128. All 384 were detected with no unexpected mismatches. These deliberate faults were confined to simulation.

## Why the FPGA design was rebuilt

Vivado reported one `RTSTAT-10` warning on the first route. Seven outputs of the preserved read plane had no loads. This prevented the image from meeting the zero-violation requirement. The revised probe checks the four error bits, the held flag, pending work and array occupancy. It also checks the read count threshold and block retirement flags after a fill. The read plane RTL and the expected retry levels stayed the same. The changed probe requires a new FPGA route and timing report.

At 100 MHz the revised image had **+6.684 ns setup slack and +0.017 ns hold slack**. Vivado reported zero routing errors and zero DRC violations. The full FPGA design, including the GPIO interface and checker, used 940 CLB LUTs and 1,259 CLB registers. The [implementation summary](evidence/eco10/fpga.json) records all four report hashes. Query `eng_fpga_implementation` by job ID. The archive stores the reports under `out/retry/results/fpga_retry/out/`.

[KV-016 build](../engineering.html#build/kv260-retry) · [RTL version](../engineering.html#rtl/eco10-retry-probe) · [Private archive](../engineering.html#archive/gds-eco10-fpga)

The probe used the [local worktree](evidence/eco10/worktree.json) version of `hbf_rd_plane.sv`. The [synchronized design](evidence/eco10/sdd.json) at `adbdae87` has different bytes for this file. KV-016 applies to the bitstream and inputs recorded here.

The component test models lookup, sense, transfer and fill responses. [N30 acceptance](trace/V-nand-N30.md) still needs end-to-end data version checks under concurrent writes and reads, including eviction. [Host and device retry acceptance](trace/V-hbf-retry.md) also needs the retry limits, final data and status across the complete path. A probe result alone cannot qualify NAND hardware or close ASIC timing.
