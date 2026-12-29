# What does the HBF stack need to do?

[Open the dashboard](../index.html#req/need/rate) · [OCP HBF v0.7.0, 3 August 2026](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · [How to use the wiki](guide.md)

The host should be able to read from 16 independent channels at once. If one channel resets, the other 15 should keep working. Firmware needs to know when each channel is ready, which reads it can trust and how to recover after an error.

## How did we get from the PDF to a design requirement?

We imported the project’s existing HBF extraction ledger and checked it against the recorded PDF and text hashes. The ledger identifies source entries by document, page and location. The project defines its 50 features in `ontology/hbf_requirements.toml`. Its RTL reviewers wrote the detailed checks. OCP does not assign these project IDs or test results.

For example, search the local source viewer for `HBF07.p016.t01.r09`. It points to Table 2 on page 16. Follow [need/rate](../index.html#req/need/rate) to see the project target. Open [the stack throughput check](../index.html#hbf/rate_589_2) to see what still needs proof.

## Can the stack deliver 3.072 TB/s?

**The specification gives a maximum. The project asks whether we can sustain it.** Table 4 (source entry `HBF07.p016.t03.r05`) lists 3.072 TB/s as the maximum user bandwidth for speed grade 3. The project sets that figure as its acceptance threshold for simultaneous reads.

We still need a sustained read test across all 16 channels. Table 2 on page 16 gives a raw rate of 256 GB/s per channel at 32 GT/s over 64 lanes. At 75% efficiency, that leaves **192 GB/s of useful data per channel**, or **3,072 GB/s across the stack**. The project uses decimal TB/s from Table 2. The feature list on page 15 uses TiB/s, so the units need clarification.

One check covers the adapter’s raw rate. Two checks rely on older runs, and the full stack test lacks enough evidence. The next run should count each completed byte once, over the same interval on every channel.

## What should we test first?

- **Start each channel safely.** Check power, reset and link training before allowing traffic. Reset one channel while the others transfer data. See [startup](../index.html#req/need/power_up), [soft reset](../index.html#req/need/soft_reset) and [UCIe](../index.html#req/need/ucie).

- **Return the correct page.** Keep reads between 64 bytes and 4 KiB, in 64-byte steps, within a single 4 KiB page. Check what happens when a page moves during a retry. See [read size](../index.html#req/need/read_sizes), [error correction](../index.html#req/need/ecc) and [read status](../index.html#req/need/read_status).

- **Tell firmware what happened.** Check the response type before decoding a number. A read that returns [0x4](../index.html#fault/ST_UECC) reports unusable data. A write that returns [0x4](../index.html#fault/C_LIMIT) has hit the limit on unfinished writes.

## Where the design stands

The project groups HBF behavior into **50 requirements**. In the baseline review, **8 passed**, 30 need more evidence, 5 are blocked and 7 are deferred. The five blockers concern startup, reset, link operation, error correction and read status. A later test can narrow a problem without closing the original review.

The RTL review tracks **326 smaller checks**. 207 have test evidence for that review, 80 need a rerun, 18 have limited evidence, 12 have no test and 9 have no result. A feature can depend on several checks. Passing one check does not establish compliance.

[Download requirements](hbf-requirements.csv) · [Download detailed checks](hbf-checks.csv) · [Download source links](hbf-sources.csv)

## All 50 requirements

Open a requirement to see its registers, tests and physical blocks. Source entries count distinct rows linked to each feature. The last column counts checks with test evidence in the RTL review. A dash means the review assigned no detailed checks.

| What to verify | HBF reference | Source entries | Baseline | Current results |
| --- | --- | --- | --- | --- |
| [Keep all 16 channels independent](../index.html#req/need/channels) | §4.1, 4.3 | 22 | Needs evidence | 1 of 6 |
| [Sustain 3.072 TB/s from one HBF stack](../index.html#req/need/rate) | Tables 2 and 4 | 12 | Needs evidence | 1 of 4 |
| [Select a supported link speed](../index.html#req/need/grades) | Table 4 | 118 | Needs evidence | 1 of 6 |
| [Keep each read inside one page](../index.html#req/need/read_sizes) | §4.1, 5.3.1 | 13 | Passed | 2 of 9 |
| [Build a full page from smaller writes](../index.html#req/need/write_sizes) | §4.1, 4.6, 5.4.1 | 12 | Needs evidence | 6 of 9 |
| [Send each command to the right destination](../index.html#req/need/types) | §5.2.4, Table 8 | 18 | Needs evidence | 6 of 7 |
| [Keep AXI traffic intact across UCIe](../index.html#req/need/ucie) | §5.1, 5.2.1 | 49 | Blocked | 5 of 13 |
| [Verify the physical 64-lane link](../index.html#req/need/phy) | §4.4 | 37 | Deferred | — |
| [Expose only the scratchpad capacity that exists](../index.html#req/need/scratchpad) | §4.1, 11.3 | 20 | Deferred | — |
| [Let a batch request release waiting reads](../index.html#req/need/batch) | §5.3.2, Table 8 | 6 | Needs evidence | 0 of 7 |
| [Return reads in order for each ID](../index.html#req/need/read_order) | §5.2.4, 5.3.1 | 13 | Needs evidence | 2 of 10 |
| [Tell the host when read data is safe to use](../index.html#req/need/read_status) | §5.5, Table 12 | 41 | Blocked | 11 of 14 |
| [Retry a read at a different voltage](../index.html#req/need/retry) | §5.5, 11.5.1.6 | 5 | Needs evidence | 6 of 8 |
| [Read the latest write to an address](../index.html#req/need/raw) | §5.4.3, Table 12 | 6 | Needs evidence | 5 of 8 |
| [Handle an incomplete page write](../index.html#req/need/collect) | §5.4.1, 11.5.2.5 | 7 | Passed | 8 of 8 |
| [Limit the number of unfinished writes](../index.html#req/need/pending) | §11.5.2.4 | 7 | Needs evidence | 6 of 7 |
| [Write the pages of a block in sequence](../index.html#req/need/write_order) | §11.5.2.2, 11.5.2.6 | 14 | Needs evidence | 10 of 11 |
| [Recover from a failed page program](../index.html#req/need/program_fail) | §11.5.2.7 | 5 | Passed | 8 of 8 |
| [Acknowledge a write only when it finishes](../index.html#req/need/write_answer) | §5.4.1 | 7 | Needs evidence | 6 of 10 |
| [Correct recoverable errors and report lost data](../index.html#req/need/ecc) | §4.4, Table 33 | 3 | Blocked | 5 of 8 |
| [Schedule flash operations without collisions](../index.html#req/need/nand_cmd) | §4.4 | 6 | Needs evidence | 2 of 6 |
| [Warn when a block exceeds its read limit](../index.html#req/need/read_count) | §4.1, 4.4, 11.5 | 5 | Passed | 6 of 6 |
| [Replace bad blocks and report any loss of capacity](../index.html#req/need/bad_blocks) | §4.1, 11.5.2.8 | 6 | Needs evidence | 7 of 8 |
| [Remember which blocks have retired](../index.html#req/need/reduced) | §5.2.4.7, 11.5.1.8 | 21 | Needs evidence | 6 of 6 |
| [Spread erase cycles across blocks](../index.html#req/need/wear) | §11.4 | 11 | Needs evidence | 6 of 7 |
| [Swap zones without mixing up their data](../index.html#req/need/zones) | §5.2.4.6, 11.4.1 | 21 | Passed | 8 of 8 |
| [Refresh data before it becomes unreliable](../index.html#req/need/refresh) | §11.5, Table 33 | 15 | Needs evidence | 2 of 5 |
| [Prepare the flash before serving requests](../index.html#req/need/nand_init) | §4.4, 7.4 | 1 | Needs evidence | 2 of 10 |
| [Detect and repair failed vertical connections](../index.html#req/need/tsv) | §4.1, 4.4 | 1 | Deferred | — |
| [Read back the features firmware selects](../index.html#req/need/admin_feature) | §5.2.4.1, 5.2.4.2 | 20 | Passed | 6 of 6 |
| [Erase exactly the requested region](../index.html#req/need/admin_erase) | §5.2.4.3, 12.2 | 10 | Passed | 9 of 9 |
| [Keep accurate health and error logs](../index.html#req/need/admin_log) | §5.2.4.4 | 10 | Needs evidence | 7 of 8 |
| [Run a built-in memory test](../index.html#req/need/admin_bist) | §5.2.4.5, 8.9 | 23 | Deferred | 1 of 1 |
| [Count link errors on the right channel](../index.html#req/need/admin_ucie) | Table 9 | 1 | Needs evidence | 1 of 2 |
| [Keep both paths to a register consistent](../index.html#req/need/admin_reg) | §5.2.4.8, 5.2.4.9 | 21 | Needs evidence | 5 of 6 |
| [Report the actual flash layout](../index.html#req/need/geometry) | §5.7 | 25 | Needs evidence | 1 of 3 |
| [Let firmware configure and inspect each channel](../index.html#req/need/mmio) | §5.9.2, Table 16 | 108 | Passed | 14 of 15 |
| [Keep essential registers available during power changes](../index.html#req/need/always_on) | §5.9.1, Table 15 | 55 | Needs evidence | 1 of 9 |
| [Read and write registers over the sideband](../index.html#req/need/sideband) | §5.8 | 39 | Needs evidence | 2 of 5 |
| [Notify the host when a channel needs attention](../index.html#req/need/irq) | Table 11 | 0 | Needs evidence | 2 of 5 |
| [Protect data across external resets](../index.html#req/need/resets) | §7.3 | 10 | Needs evidence | 6 of 7 |
| [Restart a channel from firmware](../index.html#req/need/soft_reset) | §5.9.2.5 | 3 | Blocked | 5 of 6 |
| [Bring each channel to Ready](../index.html#req/need/power_up) | §7.4, 7.5 | 57 | Blocked | 5 of 10 |
| [Save the mapping before shutdown](../index.html#req/need/stop) | §5.9.2.3, 5.9.2.4, 7.6 | 0 | Needs evidence | 3 of 8 |
| [Slow traffic as the stack heats up](../index.html#req/need/heat) | §9.2, Table 34 | 28 | Needs evidence | 7 of 11 |
| [Latch a critical temperature alarm](../index.html#req/need/cattrip) | §4.5.2, 9.2 | 6 | Needs evidence | 4 of 6 |
| [Control access to the manufacturing test ports](../index.html#req/need/test_ports) | §4.1, 8.3 to 8.7 | 237 | Deferred | — |
| [Update device firmware safely](../index.html#req/need/firmware) | §8.8 | 24 | Deferred | — |
| [Apply the selected data protection features](../index.html#req/need/security) | §12 | 11 | Deferred | — |
| [Fit the base die and link modules in the package](../index.html#req/need/outline) | §10.1 to 10.3 | 12 | Needs evidence | — |

### Why do two features show zero source entries?

The baseline links 48 of 50 features to individual source IDs. The other two have PDF references and project tests. We kept the original mapping so the missing links stay visible.

- [Interrupts](../index.html#req/need/irq) refer to the device IRQ signal in Table 11 on page 55. The ledger treated that row as a duplicate of a host-side entry on page 54. The signal definition alone does not specify all five interrupt tests.

- [Orderly shutdown](../index.html#req/need/stop) refers to sections 5.9.2.3, 5.9.2.4 and 7.6. The ledger assigns the enable and shutdown status rows on page 72 to register access. The project checks for shutdown also cover data recovery.

## How much of the specification did we review?

The review covered 1,717 items in the HBF PDF. After setting aside 559 items and 19 duplicates, the team kept **1,139 source entries**. They include table rows, limits, recommendations and background. The count includes entries filed under UCIe when they come from the HBF PDF.

**1,126 entries link to at least one design requirement** across the SoC. The remaining 13 need a decision on how to classify them. A link tells you where to look for a test. It says nothing about the outcome.

Of the linked entries, 1,114 point to one or more HBF features. The other 12 point only to requirements in other design areas. The review kept 573 table rows, 202 descriptions of behavior, 142 constraints, 79 entries with explicit wording, 66 conditions, 63 parameters and 14 recommendations.

| Chapter | Topic | Source entries | Linked |
| --- | --- | --- | --- |
| 4 | Product and performance | 107 | 107 |
| 5 | UCIe host interface | 533 | 529 |
| 6 | AXI link layer | 15 | 15 |
| 7 | Electrical limits | 78 | 75 |
| 8 | Test and debug | 251 | 251 |
| 9 | Reliability | 38 | 33 |
| 10 | Packaging | 11 | 11 |
| 11 | Firmware and software | 95 | 94 |
| 12 | Security | 11 | 11 |

### Which entries still need a decision?

| Source ID | Section | Review question |
| --- | --- | --- |
| HBF07.p060.b01.s01 | 5.6 | Check whether the introduction adds a write error rule. |
| HBF07.p062.t01.r04 | 5.6 | Check the temporary block response during recovery. |
| HBF07.p062.t01.r05 | 5.6 | Confirm how to handle reserved status values. |
| HBF07.p062.t01.r06 | 5.6 | Decide which vendor status values apply. |
| HBF07.p080.b02.s06 | 7.1 | Review the interoperability context across vendors. |
| HBF07.p081.t01.r02 | 7.2 | Check whether this row only labels limits and recommended values. |
| HBF07.p084.t01.r02 | 7.5 | Check whether this row only labels decimal places. |
| HBF07.p106.b01.s03 | 9 | Check how the workload affects the endurance rating. |
| HBF07.p106.b02.s02 | 9 | Identify which lifetime assumptions the design needs. |
| HBF07.p109.b01.s03 | 9.3 | Check the die-to-die microbump ESD requirement. |
| HBF07.p109.b01.s04 | 9.3 | Identify applicable chip-to-chip microbump ESD tests. |
| HBF07.p109.b02.s01 | 9.3 | Check whether this paragraph only defines abbreviations. |
| HBF07.p123.b03.s01 | 11.5.2.9 | Check which requests the device blocks during recovery. |

## How to reproduce the numbers

This is the 2026-12-29 snapshot. The baseline uses design review `6dd5fdac2c6a`. The detailed checks use the separate RTL review recorded in the [lab notes in Korean](lab.md). These are project interpretations. The PDF governs the specification.

A local installation with the source material can open `.local/hbf/index.html` to search the extracted wording and jump to the original page. In the database, join `hbf_check.requirement` to `hbf_requirements.id`. For source entries, join `hbf_source.id` to `candidate_link.source_id`. These links can lead to more than one design area. PDF pages and line numbers refer to the pinned document and its local text export.

```sh
python3 tools/status.py hbf
python3 tools/status.py hbf need/rate
python3 tools/status.py hbf HBF07.p062.t01.r04
```
