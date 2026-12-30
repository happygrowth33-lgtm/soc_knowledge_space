# Physical design and PPA · V10.1

[Open the English dashboard locally](../physical.html) · [Die summaries](../wiki/physical/index.md) · [Schema](../db/physical.sql) · [SQL examples](../db/physical_queries.sql)

## Reproduce the inventory

Run `make` in Knowledge Space with Python 3.11 or later. It builds the distribution offline from the reviewed [scope](scope.json), [design reports](reports.json), original placement catalog, SDD links, plans and V10 evidence. Query `db/soc.sqlite` with a read-only connection.

```sh
python3 tools/context.py PPA
python3 tools/context.py PPA-base
python3 tools/context.py pe_row_fp4 --full
python3 tools/context.py need/ecc --full
make v101-check DESIGN=../Anthropic_concept_to_gds
```

The last command also reads the pinned design Git objects and checks V8.1 and V10. To review a new baseline, choose the full design commit in [capture.py](../tools/physical/capture.py), run `python3 tools/physical/capture.py ../Anthropic_concept_to_gds`, review the diff and reconcile the original layout catalog, counts, memory shapes and scope. Run both checks again. The [companion database](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/tree/main/ontology/mapping) is exported from a reviewed Knowledge Space commit. Automatic requirement intake leaves this baseline pinned.

## Counting rules

- The design commit and file object IDs are in `ppa_package` and `ppa_source`. The run selection comes from `tools/block_status/stages.json`. Multiplicity comes from `results/floorplan_check.json`. Keep both run names when they differ.
- Each row in `ppa_inventory` is one block type on one die type. Multiply the block's own reported standard cells by copies per die, then by die count. A hard child counts as a macro in its parent and contributes its own standard cells once via its placement row. Leaf macro counts subtract hard children. The same UCIe adapter has separate placements on both types of dies. Nine reference layouts have no placement in the package.
- The six logic dies use different stages of the ASAP7 predictive design flow. The figures exclude NAND array dies, HBM stacks, SRAM internals, filler, analog PHY and uncounted logic. `npu_strip` has a blank catalog count. Its floorplan reports 15 child macros and zero own standard cells. The HBM controller has a catalog count with no detailed standard-cell area. Known area is the sum of available cell areas. Die outline includes other uses and whitespace.
- For NPU, macro capacity includes physical width padding. HBF logical RAM counts include the link and retry buffers. Banking and padding mean that logical units and leaf macros can differ. Keep these bases separate.
- `ppa_gap_estimate` stores area budgets, copies and rationale for 13 uncounted items. Only DMA and the HBF processor have separately stated logic budgets. For each, the illustrative count per unit equals the logic budget times standard cells per mm² on its die, weighted by reported cell area. The MCU budget is an upper limit. Neither scenario contributes to the baseline. Candidate plans are review suggestions.

## Reading evidence

- Phase reports include synthesis, floorplan, placement, clock tree, global route, detailed route and final reports when present. `NULL` means no recorded value. Stage timing is in ps, stage tool power in W, activity estimates in mW and block areas in µm². Corner results are separate. Frequency and power cannot be combined into a package claim without common clocks, activity and operating conditions.
- `ppa_input` compares the recorded build hashes with the chosen design revision. A match covers only listed inputs. The stage label belongs to the block catalog. A same-name GDS, zero routing DRC or a block marked accepted cannot establish production signoff. There is no public LVS deck for this flow.
- `ppa_trace` links ARD, SoC, subsystem, IP, plans, RTL and layout evidence. A blank RTL field denotes broader physical scope. In the full database use `sdd_condition`, `eng_history` and `eng_eco_trace` for review. Count a shared block once per die. Per-requirement hardware counts overlap and cannot be added.
- Use `ppa_mapping_coverage` to locate missing block-level allocations. `ppa_parent_context` follows nested hard macros for discovery. It does not add an IP to a block or change verification.
- `ppa_build` and `ppa_trial` describe separate V10 experiments. Compare routed instance counts between comparable runs only. `ppa_change_delta` keeps one delta per ECO. A regression link in `ppa_change_trace` gives review scope and makes no causal attribution. Unpaired builds retain null deltas. No acceptance decision is inferred here.
