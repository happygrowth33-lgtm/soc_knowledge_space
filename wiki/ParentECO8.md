# Which RTL produced the ECO8 layout?

[Open the GDS dashboard](../engineering.html#gds) · [Compare read RTL](../engineering.html#rtl/eco8-read) · [Compare data RTL](../engineering.html#rtl/eco8-data) · [All parent attempts](parent-runs.csv) · [Later ECO9 experiments](ParentECO9.md) · [KV-014](../engineering.html#build/kv260-banks)

**Decision — keep ECO8 as a review candidate.** Both HBF parents still exceed routing capacity and miss timing. The data block improves under the same physical recipe. The read core regresses. ECO7 remains the [integration baseline](IntegrationECO7.md). Neither snapshot is ready for fabrication.

## What changed

The read path captures two 576-bit codewords and the 514-bit crossbar response in smaller banks. The data path does the same for the write pair and the 512-bit host and memory paths. Each bank holds its contents when idle. The existing write priority is preserved when boot data and host data arrive together.

| Parent | Frozen version | Version in candidate | Changed design files | Mapped logic |
|---|---|---|---|---:|
| Read | [eco7-read](evidence/eco8/eco7-read.json) | [eco8-read](evidence/eco8/eco8-read.json) | [Fill](../engineering/gds/eco8/hbf_rd_fill.sv) and [crossbar](../engineering/gds/eco8/hbf_rd_xbar.sv) | 61,679 → 62,065 |
| Data | [eco7-data](evidence/eco8/eco7-data.json) | [eco8-data](evidence/eco8/eco8-data.json) | [Command](../engineering/gds/eco8/hbf_cmd.sv) and [data memory](../engineering/gds/eco8/hbf_wr_dat.sv) | 82,394 → 83,727 |
| UCIe adapter | [eco7-adapter](evidence/eco8/eco7-adapter.json) | Same routed layout | None | 62,367 |

Yosys rebuilt the changed parents. The ASAP7 flow uses `HBF_ASAP7_BANKS` and a [library cell declaration](../engineering/gds/eco8/buffer.sv). The FPGA uses portable RTL. Each version records the input files available at that parent boundary, including RAM models and child declarations. The manifests describe archived working files and have no design Git commit assigned.

### Why the dashboard shows two counts

**ECO7 → ECO8** compares each candidate with the preceding archived build. Two design files changed in each parent. The technology cell declaration is an additional input in both.

**Inputs vs snapshot** uses the recorded design commit ¤0b531130¤. The read build shares seven paths with that snapshot and two differ. The data build shares 17 paths and three differ. The third path, ¤hbf_wr_pln.sv¤, already differed in ECO7. RAM models, the child header and the technology declaration sit outside the captured file set. All 10 read inputs and 19 data inputs match their respective archive records. The two counts describe different comparisons.

## Which numbers belong to the GDS?

The [candidate GDS](../engineering.html#archive/gds-eco8-assembly) contains the two **post-CTS** snapshots below. Each uses a physical buffer tree on high-fanout signal nets, with at most 20 loads per leaf. Global routing was run on those clock trees to estimate timing. The guide files are separate from the geometry. The unchanged UCIe adapter has detailed wires.

| Parent | After CTS, excluding macros | Global overflow | SS setup / hold (ps) | FF setup / hold (ps) | SS / FF power (mW) |
|---|---:|---:|---:|---:|---:|
| [Read, ECO7 replay](../engineering.html#build/eco8-rerun-branch20-original-read) | 68,275 | 2,493,590 | −16,291.479 / −755.388 | −17,241.348 / −510.167 | 214 / 270 |
| [Read, ECO8](../engineering.html#build/eco8-rerun-branch20-banks-read) | 68,213 | 2,728,883 | −17,916.365 / −852.571 | −23,517.477 / −534.348 | 217 / 274 |
| [Data, ECO7 replay](../engineering.html#build/eco8-rerun-branch20-original-data) | 87,603 | 2,211,327 | −10,031.364 / −1,000.473 | −5,018.713 / −494.724 | 79.4 / 110 |
| [Data, ECO8](../engineering.html#build/eco8-rerun-branch20-banks-data) | 88,712 | 1,904,421 | −7,935.736 / −936.194 | −3,689.973 / −425.829 | 77.4 / 107 |

All four rows use a 1,000 ps target and zero extra congestion iterations. The ECO7 rows repeat the older netlists under the ECO8 recipe. Results from the older four-iteration search are outside this comparison. Negative slack means a violation. Power assumes default activity and the available macro models. These are pre-route estimates for individual parents. Detailed DRC, extracted timing and chip power remain unmeasured for the new parents.

[Stream manifest](evidence/eco8/assembly.json) · [Independent readback](evidence/eco8/independent.json) · [Endpoint check](evidence/eco8/contacts.json)

KLayout wrote the 16-channel HBF base die. gdstk reopened all 1,531 cell definitions, checked 19,879 parent signal pins and found zero unresolved references. The layout includes 29 abstract cell types. Each channel still has **40,895 of 54,008** upper nets without wires. This file represents one partial base die. It does not establish a complete SoC GDS.

## What passed verification?

| Evidence | Scope | Result |
|---|---|---|
| [Read regression](evidence/eco8/hbf_read_tests.json) | Verilator and cocotb, `PL_LG=5`, seed 807 | 30 of 30 |
| [Write regression](evidence/eco8/hbf_wr_tests.json) | Verilator and cocotb, `DAT=1`, seed 807 | 46 of 46 |
| [Hardware](evidence/eco8/kv260.json) and [board log](evidence/eco8/board.log) | Four capture primitives, one [shared probe](../engineering/gds/eco8/probe.sv) | 512 seeds × 64 steps matched XSim and both Verilator modes |
| [KV260 implementation](evidence/eco8/fpga.json) | Vivado, 100 MHz, 7,858 flip-flops, 3,004 logic LUTs | Setup +4.608 ns, hold +0.008 ns, zero routing errors or DRC violations |
| [Physical connectivity](evidence/eco8/links.json) | Six buffer trees, signal pins compared before and after collapsing inserted non-inverting buffers | All six endpoint sets matched |

The host simulation copy uses equivalent checks for two assertion constructs unsupported by the installed Verilator. The [regression package](../engineering.html#archive/gds-eco8-regression) includes the compatibility patch. Synthesis used the archived design files. The register probe checks held data, partial final banks and overlapping selects against independent registers. It is one shared test across two parents. Its 32,768 steps are counted once. The starter firmware was restored, the boot files were unchanged and the test package was removed.

These checks do not exercise the entire channel on hardware. **12 of 262 requirements** retain previous board evidence. KV-014 adds component evidence only. A requirement link identifies potentially affected work and carries no automatic pass.

## How to trace a rerun

1. Follow `rtl_version` and `rtl_file` to the exact inputs. `eng_parent_change` identifies the four changed design files and the technology declaration.
2. Use `eng_parent_model` to find the synthesis recipe, log and linked netlist. A single source version can have many builds.
3. Read `eng_parent_history` to see the recipe, restart, stage, cells, congestion, estimated timing and power. `eng_parent_step` lists only checkpoints created in that attempt. Follow `parent` to find inherited stages. The constraints include separate SS and FF I/O clock latencies. The read core uses 1,156 and 654.5 ps respectively.
4. `eng_parent_comparison` pairs the two RTL versions only when the recipe and both corners match. `eng_candidate_parent` identifies the specific DEF used by each parent in the GDS.
5. For an individual file, follow its [private archive](../engineering.html#archive/gds-eco8-evidence) entry. The [catalog](../engineering/records/archives/gds-20261231-eco8.json) pins object generations, file sizes and hashes. The bucket location stays outside Git.

The 30 attempts include nine initial runs, nine reproductions, six buffer tree experiments and six routing iterations. Six initial runs retain reports only after loss of temporary VM storage. All nine initial runs were repeated. Each reproduction has its own identifiers and checkpoints. Counts, overflow, wire length, both corners, power estimates and electrical violation counts matched for each pair. A reproduced checkpoint never replaces an earlier artifact.

```sh
python3 tools/context.py eco8-read --full
python3 tools/context.py eco8-rerun-branch20-banks-data
python3 tools/context.py KV-014
```

## What the experiment taught us

The number of input loads on each `nq_valid` dropped from 2,305 to 33. At the same settings the read block still became more congested. The next read experiment should isolate reset distribution and long inter-macro paths while holding the placement and both clock constraints fixed. On data, compare targeted repeaters with broad electrical repair. Keep the requirement verdicts unchanged until the relevant end-to-end tests pass.
