# From an IP requirement to its evidence

**Current V10 model.** A requirement can have a design plan, tests and physical measurements at different revisions. Use a build ID to identify the precise configuration behind a claim. A board run covers its recorded scenario. A release reviewer checks the remaining conditions separately.

[Mermaid source](../diagrams/system_overview.mmd)　/　[Database relationships](database_erd.md)　/　[Report, pages 1–5](../reports/V10.0/README.md)

<!-- diagram: system_overview -->
```mermaid
flowchart TD
    Spec["Specification and page references"] --> ARD["ARD"]
    ARD --> Soc["SoC requirement"]
    Soc --> Sub["Subsystem requirement"]
    Sub --> IP["IP requirement"]
    IP --> FW["Registers and firmware checks"]
    IP --> Plan["Microarchitecture plan"]
    IP --> RTL["RTL version"]
    Plan -. "planned scope" .-> RTL
    RTL --> Build["Configured build"]
    Build --> Run["Simulation or KV260"]
    Build --> Layout["Synthesis and P&R"]
    Layout --> Timing["Timing, area and DRC"]
    Layout --> Storage["Private GCS archives"]
    Storage -. "object generation and hashes" .-> Evidence
    Run --> Evidence["Evidence and open conditions"]
    Timing --> Evidence
    IP --> Review["Requirement review"]
    Evidence --> Review
    Review --> Change["ECO and lessons learned"]
    Change -. "next revision" .-> RTL
    Review --> Wiki["SQLite, wiki and dashboards"]
```
<!-- /diagram -->

The diagram describes how to follow records. The arrows do not schedule jobs. The dashed paths represent a plan, a reference to an archive or a proposed next change.

## Trace a retry on a failed read

1. Open [IP-hbf-retry](../wiki/trace/IP-hbf-retry.md) for the HBF 0.7.0 source pages and the path from `ARD-03` through `SOC-03` and `SS-ECC`. The lookup key is `need/retry`.
2. Read [MA-READ-RETRY](../wiki/microarchitecture/MA-READ-RETRY.md) alongside [V-hbf-retry](../wiki/trace/V-hbf-retry.md). Firmware configures the retry policy in [RDCFG at 0x330](../wiki/fw/registers.md#rdcfg) and checks that `STAT.RDWAIT` clears.
3. Compare the `both` RTL variant across [KV-002](../engineering/records/jobs/KV-002/job.json) and [GC-001](../engineering/records/jobs/GC-001/job.json). They used different builds with the same 512 seeds. Their results agree for 32,768 reads per platform. Count the stimulus once.
4. Check [the FPGA limits](../wiki/FPGA.md). The board exercised a modeled flash response. Actual NAND voltage, host mode, retry exhaustion and returned data still require evidence. The V10 baseline for `need/retry` remains `gap`.
5. Check [the selected OpenROAD layout](../runs/2026-12-30-cloud/README.md). The gate replay passed, but SS and FF setup slack remained negative at 900 ps. The [BCH power estimate](../wiki/Engineering.md#power-boundaries) covers a different block.

## Where records live

| Store | Contents | Update path |
|---|---|---|
| Git | Reviewed specifications and references, requirement records, build manifests, compact logs and decisions | Review source changes in [data](../data/) or [engineering](../engineering/) |
| SQLite | Rebuilt [schema 12 snapshot](../db/README.md) | Regenerate from versioned inputs. Direct edits disappear at the next build. |
| Private Google Cloud Storage | Compressed original artifacts | Resolve the relative object key, generation and member hash through the [catalog](../engineering/inputs/archive.json) and [restore guide](../wiki/Engineering.md#restore-one-file). |
| Wiki and dashboards | Explanations and views of recorded results | Use the [LLM guide](../wiki/LLM.md) to query a specific requirement, build or attempt. |

From the repository root, run `python3 tools/context.py need/retry --full` to inspect the linked evidence. See the [integration proposal](integration_architecture.md) for external systems.
