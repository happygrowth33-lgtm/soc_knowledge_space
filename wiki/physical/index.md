# Physical design and PPA · V10.1

[English dashboard](../../physical.html) · [SQL](../../db/physical_queries.sql) · [Block inventory](inventory.csv) · [Gaps](gaps.csv) · [Changes](changes.csv) · [LLM wiki](../LLM.md)

Design snapshot [0b531130a9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/README.md) · [Selected runs](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/tools/block_status/stages.json) · [Placement quantities](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/floorplan_check.json) · [Accounting method](../../physical/README.md)

**1,485,861,708 reported standard cells** across the six logic dies. These projections use block results at different stages of the predictive ASAP7 flow. The totals exclude uncounted work and memory array internals.

| Die | Copies | Count per die | Package cells | Leaf macros per die | Area of reported standard cells per die | Gaps |
|---|---:|---:|---:|---:|---:|---:|
| [NPU compute die](compute.md) | 2 | 686,868,742 | 1,373,737,484 | 85,006 | 77.798 mm² (partial) | 10 |
| [HBF base die](base.md) | 4 | 28,031,056 | 112,124,224 | 2,496 | 3.874 mm² | 3 |

## Requirement coverage

Of the 45 die and block pairs, 21 lack a recorded block-level IP link. 6 of those have context through a containing block. Parent links carry no acceptance credit. See the [mapping audit](mapping.csv) and [recorded paths](trace.csv).

## Memory coverage

- Base · Logical RAM · 1,584 units · 201,891,840 bits per die.
- Compute · RAM macro · 85,006 units · 1,501,005,312 bits per die.

Keep the NPU macro capacity separate from the HBF logical RAM capacity. Neither includes HBM or NAND storage.

## ECO comparisons

A requirement linked to a change can be a regression target. This relationship alone cannot attribute an area increase to that requirement.

- [F-01](../../physical.html#change/F-01) · hbf_rd_plane · plane-before → plane-after · No comparable pair of routed builds.
- [P-01](../../physical.html#change/P-01) · hbf_rd_dir · route-both_timing → route-local_both · +65 routed instances and +7 µm² outline.

## Coverage limits

- Analog PHY · High-speed analog macros and package interfaces without standard-cell reports.
- Filler · Excluded from the reported standard-cell count.
- HBM4 · Memory stacks. Controller logic on the NPU is counted separately.
- NAND core die · Flash array, peripheral circuitry and media in the four HBF stacks.
- SRAM bit cells · Macro internals stay outside the logical standard-cell sum.

[LVS limitations](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/docs/parts/gds_section.md) · GDS availability and DRC alone cannot establish signoff.
