# ECO11 read and write regressions

[Simulation results](evidence/eco11/simulations.json) · [Input manifests](evidence/eco11/sim_inputs.json) · [KV-017](RetryECO11.md) · [Original logs](../engineering.html#archive/gds-eco11-simulation)

**The local read path passed all 30 checks. The synchronized version failed one.** The local write path exceeded its plane return budget on one seed. The `drain` scheduler candidate passed all 46 write checks on each of six seeds. In the original comparison, 515 of 520 test executions passed. The four additional seeds passed another 184 checks. These totals include repeated tests and preserve all five failures.

## Which RTL was tested?

Each pair uses the same bench, reference code, configuration and simulation tools. The [local worktree](evidence/eco10/worktree.json) and the [synchronized commit](evidence/eco10/sdd.json) differ on seven of the 28 inputs in the earlier parent and probe review. The complete read and write simulations include the two directory implementations that the parent synthesis boundary abstracts. The adapter package lies outside both benches.

| Suite | Files in each manifest | RTL files that differed between the worktree and [adbdae87](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/commit/adbdae87028454664a39f33ec55fdc32b1b54b9e) |
|---|---:|---|
| Read | 22 | `hbf_rd_dir.sv`, `hbf_rd_fill.sv`, `hbf_rd_plane.sv`, `hbf_rd_xbar.sv` |
| Write | 35 | `hbf_cmd.sv`, `hbf_wr_dat.sv`, `hbf_wr_dir.sv`, `hbf_wr_pln.sv` |

Each simulation version has its own RTL hash. The database retains the checker hash, command, seed, XML, console log and individual test outcomes. A matching parent netlist cannot identify every input to these simulations.

## Read retry after a write

Seed 909 exercised 32 planes with scrambling disabled and the layout configuration enabled. Both builds used Verilator 5.046 and the corrected [ECO9 reference](ParentECO9.md).

| Input | Passed | Failed | Simulated time |
|---|---:|---:|---:|
| Local | 30 | 0 | 914,930 ns |
| Synchronized | 29 | 1 | 900,336 ns |

The synchronized `anything` test saw a sense on plane 20 at time 4,505 for page `0x4014`, level 1. The checker expected page `0x8014` at level 0 for the request at 4,728. Four source files differ, so this trace alone cannot assign the mismatch to one module. The [board comparison](RetryECO11.md) isolates the retry behavior of one plane. [NAND N30](trace/IP-nand-N30.md) still requires end-to-end freshness under concurrent traffic.

## How quickly does a write return its plane?

The `DAT=1` write suite exercised the controller and data partitions with 16 planes, Verilator 5.054 and 46 checks per seed. Verilator 5.046 rejected the original combined assertion in `hbf_wr_ld.sv`. Both parser failures are archived separately from the functional results. All functional runs retained the RTL assertions.

The `limit_edge` test keeps the pending page table at its configured limit while reads may still need those pages. With no NAND beat stalls, a plane used only for a program must return within **200 cycles** beyond the program time. This is a project test limit. The `at_once` check separately tests how quickly parallel programs start when the controller opens the program window.

| Scheduler | Seed 1 passed | Seed 2 passed | Worst overhead in `limit_edge`, seeds 1 / 2 | Failing check |
|---|---:|---:|---:|---|
| Synchronized | 46 | 46 | 121 / 140 cycles | None |
| Local, up to three reservations | 45 | 46 | 228 / 174 cycles | `limit_edge`, seed 1 |
| `repair`, up to two reservations | 46 | 45 | 199 / 210 cycles | `limit_edge`, seed 2 |
| `single`, one reservation | 45 | 45 | 155 / 166 cycles | `at_once`, both seeds |
| `drain`, second reservation only while no planes are retiring | 46 | 46 | 155 / 166 cycles | None |

For local seed 1, plane 0 became unavailable at cycle 17,766. Programming began at 17,838 and completed at 18,143. The plane returned at 18,299. The two waits were 72 and 156 cycles, giving 228 cycles total. The two-reservation trial moved the failure to seed 2 on plane 3. Its waits were 116 and 94 cycles. The successful cases retain the reported maximum in the console log. The stock checker removes successful per-test traces, so their detailed interval fields remain empty.

Running `limit_edge` in isolation passed on seeds 1 through 4 for both the local and two-reservation designs. Those eight diagnostic executions are excluded from the suite totals. Reproduce the failures with the full ordered suite.

## Why keep the drain candidate?

Releasing a plane immediately after programming can expose it before the mapping update is acknowledged. The candidate keeps the local directory release handshake and changes only [`hbf_wr_pln.sv`](../engineering/gds/eco11/hbf_wr_pln.sv). It permits one reservation for progress and delays a second while any plane is finishing or waiting for the directory. This preserved the parallel-start check and kept both observed stalls within budget.

The extra stress runs reused the same drain binary and repeated the 46 tests in the original order. Worst `limit_edge` overheads were 151, 169, 170 and 146 cycles for seeds 3 through 6 respectively. Across all six seeds, the highest measured overhead left 30 cycles of margin.

This is a candidate for further testing. Verify sustained write bandwidth, larger plane counts, mapping races and stall distributions before selecting the change. The six seeds provide no proof of a universal 200-cycle bound. Use the archived RTL and controller together when replaying the candidate. Its directory handshake differs from the synchronized pair.

```sql
SELECT r.variant, r.suite, r.seed, r.passed, r.tests, r.status,
       p.overhead_cycles, p.bound_cycles, f.test, f.detail
FROM eng_eco11_regression r
LEFT JOIN eng_eco11_plane_latency p USING(attempt)
LEFT JOIN eng_eco11_failure f USING(attempt)
ORDER BY r.suite, r.variant, r.seed;
```
