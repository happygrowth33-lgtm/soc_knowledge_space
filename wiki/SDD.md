# SDD · SoC Knowledge Space ↔ Concept to GDS

[Design review 92dd1d85](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/tree/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping) · [RTL c7a34979](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/tree/c7a349799b765724603b5a0f43693a98dc12babf) · [Dashboard](../index.html#sdd/sys/S31) · [CSV](sdd.csv) · [SQLite](../db/README.md) · [운영과 판정 기준](SDD-workflow.md)

Each linked IP has one decision. The repositories’ architecture paths are independent. The hardware denominator keeps deferred items, excludes the model-only item and leaves proposals separate. A passing check or previous layout run does not grant product approval.

| Area | Linked | Proposed | HW | Implemented | Verified | Blocked | Approval records |
|---|---:|---:|---:|---:|---:|---:|---:|
| [HBF](sdd/HBF.md) | 50 | 0 | 50 | 30 | 8 | 5 | 0 |
| [NAND](sdd/NAND.md) | 44 | 21 | 44 | 25 | 25 | 1 | 0 |
| [NPU](sdd/NPU.md) | 23 | 0 | 22 | 11 | 0 | 1 | 0 |
| [SYS](sdd/SYS.md) | 38 | 0 | 38 | 5 | 5 | 0 | 0 |
| [TSV](sdd/TSV.md) | 28 | 0 | 28 | 3 | 3 | 0 | 0 |
| [UCIe](sdd/UCIe.md) | 17 | 41 | 17 | 9 | 8 | 1 | 0 |
| **Total** | 200 | 62 | 199 | 83 | 49 | 8 | 0 |

## HBF review differences

Compare the Knowledge Space lab snapshot with the design graph. Both are observations. The acceptance review is a third record. Check the build and test inputs before resolving a difference. Open the IP to see individual check IDs.

| IP | Lab | Design graph | Different checks | Acceptance review |
|---|---|---|---:|---|
| [need/always_on](sdd/HBF.md#ip-hbf-always_on) | older | tested | 8 | gap |
| [need/batch](sdd/HBF.md#ip-hbf-batch) | open | open | 5 | gap |
| [need/cattrip](sdd/HBF.md#ip-hbf-cattrip) | open | open | 1 | gap |
| [need/channels](sdd/HBF.md#ip-hbf-channels) | older | older | 4 | gap |
| [need/ecc](sdd/HBF.md#ip-hbf-ecc) | open | failed | 3 | blocked |
| [need/geometry](sdd/HBF.md#ip-hbf-geometry) | older | older | 1 | gap |
| [need/grades](sdd/HBF.md#ip-hbf-grades) | open | open | 2 | gap |
| [need/heat](sdd/HBF.md#ip-hbf-heat) | open | open | 2 | gap |
| [need/irq](sdd/HBF.md#ip-hbf-irq) | open | open | 2 | gap |
| [need/mmio](sdd/HBF.md#ip-hbf-mmio) | older | tested | 1 | pass |
| [need/nand_cmd](sdd/HBF.md#ip-hbf-nand_cmd) | older | tested | 4 | gap |
| [need/nand_init](sdd/HBF.md#ip-hbf-nand_init) | open | open | 6 | gap |
| [need/power_up](sdd/HBF.md#ip-hbf-power_up) | older | older | 4 | blocked |
| [need/rate](sdd/HBF.md#ip-hbf-rate) | open | open | 2 | gap |
| [need/raw](sdd/HBF.md#ip-hbf-raw) | open | open | 2 | gap |
| [need/read_order](sdd/HBF.md#ip-hbf-read_order) | open | open | 7 | gap |
| [need/read_sizes](sdd/HBF.md#ip-hbf-read_sizes) | older | tested | 7 | pass |
| [need/read_status](sdd/HBF.md#ip-hbf-read_status) | open | failed | 3 | blocked |
| [need/resets](sdd/HBF.md#ip-hbf-resets) | older | tested | 1 | gap |
| [need/retry](sdd/HBF.md#ip-hbf-retry) | open | open | 1 | gap |
| [need/sideband](sdd/HBF.md#ip-hbf-sideband) | open | open | 2 | gap |
| [need/soft_reset](sdd/HBF.md#ip-hbf-soft_reset) | older | tested | 1 | blocked |
| [need/stop](sdd/HBF.md#ip-hbf-stop) | open | open | 4 | gap |
| [need/ucie](sdd/HBF.md#ip-hbf-ucie) | open | open | 1 | blocked |
| [need/wear](sdd/HBF.md#ip-hbf-wear) | older | tested | 1 | gap |
| [need/write_sizes](sdd/HBF.md#ip-hbf-write_sizes) | open | open | 1 | gap |
