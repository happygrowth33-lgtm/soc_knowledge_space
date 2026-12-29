# How to use the SoC knowledge base

## Which requirements have run on the FPGA?

Open [FPGA](../index.html#fpga/need/retry) in the local dashboard. The status filter shows the latest board run, earlier tests and IPs without a record. Select an IP and compare its measured behavior and remaining work. The [SDD tracker](../sdd.html#need/retry) also filters by KV260 evidence. The [FPGA matrix](FPGA.md) works directly on GitHub. A passing Vivado implementation alone does not count as a physical test.

[Open the dashboard](../index.html) · [HBF requirements](HBF.md) · [SQLite database](../db/soc.sqlite) · [C register definitions](../include/hbf_regs.h)

The dashboard opens on HBF. Choose **All areas** or **Reset** to see the full design. Use [Retests](../index.html#retest/nand/N30) for the latest measurements on the 28 originally blocked requirements. Each baseline and proposal retains its original review status.

The [read directory report](../runs/2026-12-30-directory/README.md) explains which cases used real hardware and which used modeled flash. [Open the layout](../index.html#pnr/hbf_rd_dir) and select **Compare directory runs** to see the tradeoffs. In the database, query `requirement_run` with `id='DIR-KV260'` to trace the board result back to the related requirements.

## Which result can firmware rely on?

1. Open **Architecture** and choose **Goals**. Select [ARD-03](trace/ARD-03.md) for the page version the host should receive after a retry.
2. Open [SS-ECC](trace/SS-ECC.md). Compare the stimulus, pass criterion and evidence list with your run. Log the mapping generation and retry level for each request.
3. Follow [nand/N30](trace/IP-nand-N30.md) to the [verification record](trace/V-nand-N30.md). The [new comparison](../runs/2026-12-29-retry/README.md#retry) shows the original `0x4` failure and all 64 corrected beats.
4. Check [hbf_rd_dir](trace/PNR-hbf_rd_dir.md) before citing its timing. The modified plane met 900 ps in two corners. Its parent directory still has setup and slew violations.

For a reverse lookup, start with [RDCFG](../index.html#fw/RDCFG), select `nand/N30` and expand **From architecture to verification**. All [34 subsystem reviews](ARD.md) are available directly in Markdown.

## Does the stack meet its bandwidth target?

Open [the throughput requirement](../index.html#req/need/rate). The first paragraph gives the target. The note below it explains what the team has measured. Select a check to see the test condition, the source page and the evidence available for that check.

Table 4 on page 16 of OCP HBF 0.7.0 lists a maximum of 3.072 TB/s for speed grade 3. The project tests whether all 16 channels can sustain at least 192 GB/s of read data each at the same time. The adapter test covers raw throughput. The stack still needs an end-to-end test.

Open **From architecture to verification** to follow the design decisions. The original engineering notes are in Korean. The dashboard keeps the same IDs and explains the intent in English.

| Level | Example | What it tells you |
| --- | --- | --- |
| Architecture goal | ARD-01 | Why the system needs to read from all channels at once |
| SoC requirement | SOC-01 | How much data the full stack must deliver |
| Subsystem | SS-IO | Which ports and channels to measure together |
| IP requirement | IP-hbf-rate | What the implementation needs to do |
| Verification | V-hbf-rate | What the team tested and which results are missing |
| Place and route | [hbf_base_die_ch](../index.html#pnr/hbf_base_die_ch) | Which block has a physical design record and why it may need another run |

## Where should firmware engineers start?

1. Open [RDCFG at offset 0x330](../index.html#fw/RDCFG). Check the retry owner, retry limit and error warning fields. This offset is relative to a channel’s register window.
2. Follow [the page retry requirement](../index.html#req/nand/N30). After a write, restart at level 0. The tested RTL remembers the invalidation only while the failed row tag is resident. Keep a version or serialize writers across retries.
3. Open [the read directory](../index.html#pnr/hbf_rd_dir) to see why the physical block needs review. Compare the [latest route and timing](retests.md#physical-design) with the older review.
4. Check the request type before interpreting an error. Search **Errors & interrupts** for `0x4` to compare all three meanings.

| Request | Meaning of 0x4 | What to do |
| --- | --- | --- |
| [Read](../index.html#fault/ST_UECC) | The data could not be corrected. | Discard it. Record the address, retry level and page version. |
| [Write](../index.html#fault/C_LIMIT) | Too many pages are pending. | Collect completions and check MAXDLU and WRCFG. |
| [Sideband](../index.html#fault/SC_CA) | The target aborted the request. | Check whether the channel is ready or in reset. |

Two details matter during recovery. Write **one** to clear a handled cause in [ISTAT](../index.html#fw/ISTAT). Write **zero** to clear the thermal event flag CES in [TMON](../index.html#fw/TMON). The response table defines [ST_DEAD](../index.html#fault/ST_DEAD), but the [later read test](../index.html#hbf/read_status_2390) expects a lost page to return 0x4 without retiring the block. Check the device revision before relying on 0x8 for reads.

## What do the labels mean?

- **Passed** means the test met the baseline criteria in the recorded setup. **Model only** limits that result to a model.
- **Needs evidence** means the review lacks enough information to close the requirement. **Blocked** identifies an issue that prevents closure. **Deferred** means the team set the work aside.
- **HBF checks** reports a separate RTL review. A check marked **Tested** can belong to a requirement that still needs evidence. **Needs a rerun** means the last result came from an earlier run.
- **Proposals** covers 21 NAND and 41 UCIe requirements outside the 200-item baseline. Old results do not automatically carry over.
- **Place & route** shows 53 historical block runs on ASAP7. Seven need another review after RTL changes. Full-chip timing and package qualification remain separate.

## How do I find the source?

Search by a requirement ID, an HBF source ID such as `HBF07.p015.b02.s01`, or a register name. For a UCIe section, open [UCIe 3.0](../index.html#spec/§3.7) and type the section number. The short topic descriptions are the project’s summaries.

The [HBF source list](hbf-sources.csv) records the page, section and design links. Use the [specification catalog](../data/sources.json) for the edition, URL and SHA-256. Read the [original HBF PDF](../raw/hbf.pdf#page=16) alongside the trace. Check the [source catalog](../raw/README.md) for the other documents. Full-text extracts stay local. When installed, open `.local/hbf/index.html` or `.local/ucie/index.html` in the project directory. Each viewer links to the PDF page.

## How do I query the database?

Run these commands from the repository root. The first one shows the review for a single HBF requirement. The second finds the source entries that still need a decision.

```sh
python3 tools/status.py hbf need/rate
sqlite3 -readonly db/soc.sqlite 'SELECT id, section FROM hbf_inventory WHERE linked = 0 ORDER BY page, id'
```

See [the query examples](../db/queries.sql) for register lookups, proposal status and physical design links.
