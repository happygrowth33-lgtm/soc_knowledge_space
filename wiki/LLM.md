# SoC knowledge space for LLMs

For a status question, first query [`eng_build_review`](BuildHistory.md) or its [CSV export](build-history.csv). Identify the build and compare its RTL, linked netlist, control and restart source. Empty comparison fields mean the evidence is unavailable. Use [KV-019](RetryECO13.md) for 512 board signatures from the 32-plane directory with modeled responses. The 2,944 individual sense events come from simulation. The first FPGA implementation, `kv260-sense-dsp`, has no hardware attempt.

For the current comparison, read [Version audit](VersionAudit.md) and query `eng_parent_checkout_summary` with `capture='ECO12-full'`. Use `selected_parent` to distinguish the layout from a later candidate. The 43 recorded RTL paths match the listed adapter and read parent inputs. The data parent still uses the earlier write scheduler. The standalone directory and FPGA experiments refer to different manifests. Use `python3 tools/context.py ECO12-full --full` to inspect affected requirements. The audit covers a dated observation, so run the read-only scan again before assuming a new checkout matches.

For the [one-hot directory](DirectoryECO13.md), compare `eco13-dir-sense` with `eco12-dir-host`. The new selector changes the linked netlist and was placed and routed again from the floorplan. Check `eng_directory_equivalence` for the selector model and `eng_directory_input_path` for the two layouts. The standalone experiment is outside the selected die.

For wiring, use [ECO19](ChannelECO19.md) and its ancestry. In `eng_upper_movement`, `inserted` includes replacement routes and `unique_gain` excludes them. For net metal added, subtract `retired_wire_um` and `retired_vias` from the corresponding geometry totals. A rerouted pair is still a single connected net.

Use [ECO12](ParentECO12.md) for physical experiments and [ECO14](ChannelECO14.md) for the layout before the route replacements. Use `eng_parent_rerun` to check reference RTL and linked netlist equality. Use `eng_parent_lineage.resumed_from` and `restart_sha256` to identify the start point. A control and a restart can be different builds. For the four spread runs, the resize trial is the control and the ECO11 branched ODB is the checkpoint. The 28 [local files](evidence/eco12/worktree.json) were unchanged between ECO11 and ECO12. Results apply to the recorded inputs and observation time.

[KV-018](RetryECO12.md) is a 512-case pass on the patched plane. [Directory tests](DirectoryECO12.md) check the routed netlist separately. Keep host-directed cases and controller-managed reads separate. Check `eng_adapter_extraction` for extracted timing and `eng_adapter_stream` for independent violations. The [ECO14 GDS](ChannelECO14.md) has 7,798 open upper nets per channel and still includes the earlier parents. Use `eng_upper_ancestry` to avoid promoting standalone layouts into the assembly.

For the earlier experiments, see [ECO11](ParentECO11.md). To explain a rerun, query `eng_parent_lineage` for the exact build, then compare `netlist_sha256`, `recipe`, `resumed_from`, `restart_sha256` and `matched_rtl_baseline`. Use `eng_parent_checkout_review` to distinguish the local captures ECO10 and ECO11 from SDD-adbdae87. The local scheduler changed between captures. [Synthesis](SynthesisECO11.md) covers 20 mappings. [Regression results](RegressionECO11.md) include five original failures and six passing seeds for the new scheduler. Use `eng_eco11_scheduler` to avoid counting the first two seeds twice.

Use [the one-file retry comparison](RetryIsolation.md) and `eng_retry_isolation` to separate the host and internal retry changes. The host-only candidate passed 30 read checks and matched the 512 previously recorded KV-016 words in simulation. Preserve the original board verdicts. The synchronized read control is the original regression, so add only four read runs to the earlier totals.

[KV-017](RetryECO11.md) failed 192 of 512 retry cases on the synchronized read plane. Report the design outcome from `eng_attempt`. Successful acquisition and firmware restoration do not qualify the design. Keep KV-016 scoped to the earlier local plane. Follow `eng_upper_ancestry` and `eng_candidate_parent` to find what the [partial die](ChannelECO11.md) actually contains. ECO11 still has 19,464 open upper nets per channel. The [standalone adapter](AdapterECO11.md) is separate. Use `eng_adapter_extraction` for SPEF timing and `eng_adapter_stream` to distinguish the router's zero markers from 301,081 independent design rule violations. Neither layout has passed signoff.

For the previous [ECO10](ParentECO10.md) trials and partial GDS, use the earlier capture. Use `python3 tools/context.py eco10-wide-reset --full` to trace a build. Read `eng_parent_physical_delta.reference_run` to find its earlier run on identical logic. Read `matched_rtl_baseline` for a different RTL version under the same physical settings. A batch name alone does not identify the RTL. In `eng_parent_checkout_review`, compare the local capture `ECO10` with the Git capture `SDD-adbdae87`. Seven of 28 paths differ, including the KV-016 read plane. The imported review baseline is separate in `eng_parent_review`. Use `eng_fpga_implementation` for KV-016 implementation slack and resources. See [rebuild decisions](ParentCI.md) for the snapshot and local design checks. Use `eng_upper_revision` and `eng_candidate_parent` to identify the actual GDS sources. Report global overflow, estimated setup and hold, missing detailed DRC and the 32,178 remaining upper nets per channel. Query `KV-016` for [one-plane retry coverage](RetryECO10.md) on `nand/N30` and `need/retry`. Device behavior and full-chip acceptance remain open.

For the [ECO9 comparison](ParentECO9.md), use `python3 tools/context.py eco9-dense-reset --full`. Check `eng_parent_lineage` for why each run started, the matched RTL baseline, checkpoint and GDS use. Check `eng_parent_test_history` for superseded checker results and `eng_parent_timing_path` for path endpoints. Compare a working tree with `python3 tools/engineering/impact.py /path/to/design eco8-read eco8-data`. Report unread inputs separately. The 16 ECO9 runs remain congested at global route. The partial GDS uses ECO8 read and data plus the routed ECO7 adapter. KV-015 covers release and mask behavior on the board. Keep its component result separate from channel, NAND and formal requirement status.

For GDS, start with [the P0 results](P0.md), [die assembly](hbf-assembly.svg), [earlier timing](Retiming.md), [initial block results](GDS.md) and [per-build CSV](gds.csv). Query `python3 tools/context.py gds-rx512-port --full` or search by SHA-256. Filter `gds` to the exact build. Distinguish new routes from existing DEF exports and diagnostic probes from product IP. Cite the targeted clock, SS and FF, electrical checks, final geometry markers, connectivity and gate replay independently. The `gds_sensitivity` periods are experiments. Check `ff_library` before quoting slack. Use `eng_latest_corner` for target timing. The original FF data in `eng_gds_corner` and earlier sweeps used mixed conditions. Current FF uses 0.77 V at 0 °C. A PDNSim rail setting does not qualify an entire library set. KV-002 provides historical reference vectors. KV-003 physically ran the reset RTL. KV-004 ran the direct probe only. Never transfer that evidence to a different queue configuration. Check `gds_candidates` and `rtl_check` independently of `replay`. The bank candidate failed XSim despite passing gate replay. Use `gds_changes` for same-input comparisons and `grid` for PDNSim, retaining the activity source, units and warnings. Query `eng_p0` and `eng_p0_path` for target slack, endpoint, sampled periods and vectorless power. KV-005 exercised NP_Q=LAT_Q=0 and KV-006 exercised NP_Q=LAT_Q=1. Use `eng_die_assembly`, `eng_die_component` and `eng_die_ram` for the latest HBF die, or query `need/ecc`. The separate `eng_die_macro` describes an earlier revision. Do not infer that trial layouts replaced the legacy directory in the assembly. Never add experimental counts to the package.

For physical design and PPA, start with [the package](physical/index.md), [NPU](physical/compute.md) and [HBF](physical/base.md). Query `python3 tools/context.py PPA`, `PPA-base`, `PPA-compute` or a block such as `pe_row_fp4`. For one requirement, inspect `ppa`, `ppa_gap_candidates` and `ppa_changes`. State the design revision, die count, measurement stage, coverage and exclusions. Use the [SQL views](../db/physical_queries.sql) to distinguish per-block, per-die and package counts. Keep scenarios, physical instances, leaf macros and standard cells separate. Shared requirement links cannot be summed.

For [architecture and diagrams](../architecture/README.md), distinguish the current [V10 relationships](../architecture/database_erd.md) from the [enterprise integration proposal](Integration.md). The [Korean report](../reports/V10.0/README.md) is pinned to `d639a81`. External systems, fictional ticket IDs and proposed private tables provide design context only. Never treat them as evidence of a live connection or a passed requirement.

Start a revision-specific review with [V10](Engineering.md). Use `python3 tools/context.py P-01 --full` for the ECO links or `python3 tools/engineering/advice.py onehot --compare both` to retrieve changed source hashes. Bind the answer to an explicit version, build and job. Report open conditions and unknown provenance. The [review suggestions](../engineering.html#advice) are proposals only.

For FPGA coverage, read [FPGA.md](FPGA.md) or query `fpga_status` and `fpga_evidence`. Use `python3 tools/context.py K26-TILEQ --full` to inspect that probe. Report the IP ID, scope, board revision, measured behavior, remaining conditions and log path. Keep physical evidence separate from simulation, FPGA implementation, ASIC timing, formal acceptance and design freshness. Count distinct requirements once across overlapping runs.

For cross-repository drift or new IDs, check [V8.1](V8.1.md). Report the versions from each source, the mapping method, pending changes and DB differences. A candidate mapping carries no acceptance credit.

For changed inputs, read [V8](V8.md) and the `revalidation` object in `tools/context.py`. Report the source revision, result scope, input mismatch and remaining tests separately from `verification_status`. An unchanged item can still be blocked.

**For current status**, start with [the retest ledger](retests.md) and [the directory experiment](../runs/2026-12-30-directory/README.md). Run `python3 tools/context.py DIR-KV260 --full` to find the requirements exercised by the board check. For a requirement such as `need/retry`, cite `experiments` for the measured outcomes, `followup` for the earlier scenario decision and `physical_trials` for routed results. Preserve the platform and test limits. Use `verification_status` and `review_note` for the original review. Keep the 32-plane FPGA probe, the 128-plane read regression and the two ASIC blocks separate. Repeated vectors contribute one set of coverage.

## Which design decisions connect an IP to RTL and PnR?

Open [Micro Architecture Planning](microarchitecture/index.md) or run `python3 tools/context.py MA-READ-ECC --full`. Each plan has an interface, data flow, control and budget checks, revision and [explicit IP assignments](../planning/allocations.tsv). The plan describes intent. Use each IP's own verification state and source versions when reporting coverage.

For example, [need/ecc](trace/IP-hbf-ecc.md) → [MA-READ-ECC](microarchitecture/MA-READ-ECC.md#ip-hbf-ecc) → `hbf_ecc_dec.sv` → [V-hbf-ecc](trace/V-hbf-ecc.md) → [PNR-hbf_ecc_dec](trace/PNR-hbf_ecc_dec.md). The reviewed implementation is full. Verification remains blocked at 6 of 8 criteria even though the decoder has a historical accepted block run. Use `python3 tools/context.py gds:rtl/hbf/hbf_ecc_dec.sv` or `python3 tools/context.py PNR-hbf_ecc_dec` to go in the reverse direction. See [queries and editing rules](../planning/README.md).

## How do I follow an IP into Concept to GDS?

Open the [SDD index](SDD.md), [crosswalk CSV](sdd.csv) or [DMA review](../index.html#sdd/sys/S31). Run `python3 tools/context.py gds:DMA_DONE --full`. Read the design paths, conditions, firmware steps and evidence URLs in `sdd` alongside the local verification status and physical review. Use `gds:SS-QUAL` for the design subsystem and `SS-QUAL` for the local allocation. A reused name can have different children. The [operating guide](SDD-workflow.md) explains the separate HBF observations and how to recheck both repositories.

Use this page to find evidence for a design question. The [dashboard](../index.html) shows the same snapshot. The working notes preserve the original Korean text, and each of the 704 linked design pages starts with an English summary.

## What should I retrieve for an architecture review?

Start with the [10 architecture goals and 34 subsystems](ARD.md). Pick the question, then read its operating assumptions, firmware responsibilities and open decisions. The [trace CSV](architecture.csv) has one row for each IP and physical target pair. Use the [database](../db/README.md) for counts by goal.

Run `python3 tools/context.py SS-ECC --full` to retrieve every retry and correction requirement in this subsystem. The JSON groups common context under `goals` and `subsystems`. Each requirement includes its own sources, IP pass criterion in `expectation`, verification status and physical targets. The full view also returns RTL locations and test records where available.

When answering, distinguish a published limit from the project's target and a proposed test from a recorded result. Cite the edition, page or line, requirement ID and test setup. For a layout, give the recorded stage, run and review note. A missing run or an unresolved operating condition must stay open.

To work backwards, try `python3 tools/context.py HBF@16` or `python3 tools/context.py UCIE@3.7`. The `citation_matches` array identifies the goals, subsystems and IPs that cite that page or section directly. The requirements list also includes their allocated children. Use a source entry such as `HBF07.p016.t01.r09` to narrow the search to one table row.

## Does one HBF stack sustain 3.072 TB/s?

**The target is still open.** The adapter has test evidence for the raw data rate. Two channel checks need another run, and the full-stack check has limited evidence. The team still needs to measure useful bytes on all 16 channels during the same interval.

| Step | Evidence | What it means |
| --- | --- | --- |
| Specification | [OCP HBF v0.7.0, page 16](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf#page=16) | Table 2 gives 3,072 GB/s per stack. Table 4 lists a maximum of 3.072 TB/s at speed grade 3. The feature list on page 15 uses TiB/s. |
| Extracted entries | [HBF source records](hbf-sources.csv) | Look up `HBF07.p016.t01.r09` and `HBF07.p016.t03.r05`. The first links directly to `need/rate`. The second also covers speed selection and the PHY. |
| Architecture | [ARD-01](trace/ARD-01.md) → [SOC-01](trace/SOC-01.md) | The project turns that maximum into a sustained read target. |
| Allocation | [SS-IO](trace/SS-IO.md) → [IP-hbf-rate](trace/IP-hbf-rate.md) | Each channel must sustain at least 192 GB/s in the same measurement window. |
| Verification | [V-hbf-rate](trace/V-hbf-rate.md) → [rate_589_2](../index.html#hbf/rate_589_2) | The baseline needs evidence. The separate RTL review has a current result for one of four checks. |
| Physical design | [Base die channel](trace/PNR-hbf_base_die_ch.md) · [FDI block](trace/PNR-hbf_base_die_fdi.md) · [System](trace/PNR-system.md) | The channel reached clock tree construction. The FDI block was accepted in its recorded run. The integrated system needs a separate review. |

## Retrieve just the context you need

Run these commands from the repository root with Python 3.11 or later. They use the checked-in SQLite database and the Python standard library.

```sh
python3 tools/context.py HBF07.p016.t01.r09 --full
python3 tools/context.py need/rate
python3 tools/context.py RDCFG
python3 tools/context.py hbf_rd_dir
python3 tools/context.py §3.7
python3 tools/wiki.py trace nand/N30
```

The JSON result includes the snapshot revision, matching requirements, design page paths, register links, source IDs and physical stages. Add `--full` for RTL locations, source relationships, detailed HBF checks and recorded baseline evidence. A source entry can match several requirements. If it has no link yet, the result retains its source metadata and an empty list of requirements.

## Where to look next

| Question | Start here | Follow up |
| --- | --- | --- |
| Which requirement came from this HBF page? | [HBF guide](HBF.md) and [source links](hbf-sources.csv) | Match `hbf_source.id` with `candidate_link.source_id`. Check the relation and page before citing a number. |
| What does firmware need to do? | [Firmware walkthrough](guide.md) | Use the register or response name to find the requirement. Compare the read, write and sideband meanings of an error code. |
| Which proposal changes the baseline? | [Graph](trace/graph.json) | Follow `refines` from a proposal to an existing IP. Old test results stay with their original requirement. |
| What did we actually test? | [HBF checks](hbf-checks.csv), [run summaries](../data/lab.json) and [lab notes](lab.md) | Keep the baseline, later tests and hardware measurements separate. Check the configuration, revision and scope of each result. |
| Which routed blocks need another review? | [Database](../db/soc.sqlite) and [queries](../db/queries.sql) | Use `physical_link` and `layout_en` for each physical target. Check both the historical stage and any newer change. |

## How the evidence fits together

The [graph](trace/graph.json) has 704 nodes and 1,449 directed relationships. Each node has an ID, type, page path, English title and English summary. Edges are triples in the order `parent, relation, child`. Follow `allocated_to` from architecture to SoC, subsystem and IP. From IP, follow `planned_in` to one or more plans. Keep the IP key when reading its RTL and evidence. Follow `verified_by` to verification and `physical_context` to each physical target. Read the graph in reverse to assess the impact of a changed block.

The [source catalog](../data/sources.json) identifies each PDF by edition, URL and hash. The shared wiki includes source locations and project interpretations. The [original HBF 0.7.0 PDF](../raw/hbf.pdf) is included. The [source catalog](../raw/README.md) describes the other documents. Extracted passages and the full-text search index stay local. With the original material installed, open `.local/hbf/index.html` to inspect a source row against the PDF. For UCIe, use `.local/ucie/index.html`.

When answering a review question, cite the requirement ID, specification edition and page, test scope and remaining uncertainty. If the tests cover only a model or the source permits several interpretations, say so. A recorded physical stage cannot establish bandwidth or product approval on its own.

[Editing and rebuild instructions](../AGENTS.md) · [Review history](log.md) · [Flat trace table](trace/trace.csv)
