# Bad-block retirement

[All plans](index.md) · [MA-BLOCK in the dashboard](../../index.html#ma/MA-BLOCK) · Draft · Revision `41acf7d0ae30`

## Micro Architecture Planning

**Interface** · Block table and spare allocator

Exclude factory marks, reserve a replacement and publish the new translation only after data is recoverable.

**Control, limits and open checks** · Exercise the final spare, exhaustion and restart. Reconcile exposed capacity with the persistent map.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/planes.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-nand-N23

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N23](../trace/IP-nand-N23.md) → **MA-BLOCK** · primary · SS-BLOCK

[nand/N23 · Keep factory-marked bad blocks out of service](../sdd/NAND.md#ip-nand-n23)

Mark a block as defective before startup and check that normal requests never select it.

Other plans · [MA-ER-AUTO](MA-ER-AUTO.md)

**RTL Implementation** · full · [rtl/hbf/hbf_blk_eng.sv L153](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L153) · [rtl/hbf/hbf_boot.sv L747](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L747)

**Verification** · [V-nand-N23](../trace/V-nand-N23.md) · pass · 2/2 criteria passed · 2 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N23)

- boot.first_start · [first_start](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N23
- clause/bad_blocks_560_2 · [test/tb/hbf_blk/test_hbf_blk.py::jobs](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)
- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-nand-N35

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N35](../trace/IP-nand-N35.md) → **MA-BLOCK** · shared · SS-BLOCK

[nand/N35 · Replace a failed block and handle the last spare](../sdd/NAND.md#ip-nand-n35)

Check each reassignment and verify the capacity report when the device runs out of replacements.

Other plans · [MA-WR-RESP](MA-WR-RESP.md)

**RTL Implementation** · full · [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172) · [rtl/hbf/hbf_blk_eng.sv L1223](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1223)

**Verification** · [V-nand-N35](../trace/V-nand-N35.md) · pass · 4/4 criteria passed · 4 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N35)

- clause/program_fail_2509 · [test/tb/hbf_wr/test_hbf_wr.py::program_fails](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/program_fail
- clause/program_fail_2519 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/program_fail
- clause/program_fail_2529 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/program_fail
- clause/program_fail_2531 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/program_fail

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)

### IP-nand-N36

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N36](../trace/IP-nand-N36.md) → **MA-BLOCK** · primary · SS-BLOCK

[nand/N36 · Warn when only one spare block remains](../sdd/NAND.md#ip-nand-n36)

Drive the spare count through the threshold and check the host notification and recovery path.

Other plans · [MA-WR-RESP](MA-WR-RESP.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172) · [rtl/hbf/hbf_csr_regs.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L196)

**Verification** · [V-nand-N36](../trace/V-nand-N36.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N36)

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)
- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)

### IP-hbf-bad_blocks

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-hbf-bad_blocks](../trace/IP-hbf-bad_blocks.md) → **MA-BLOCK** · primary · SS-BLOCK

[need/bad_blocks · Replace bad blocks and report any loss of capacity](../sdd/HBF.md#ip-hbf-bad_blocks)

Handle factory defects and failures during use. Assign each spare once and report retired addresses when spares run out.

Other plans · [MA-READ-RETRY](MA-READ-RETRY.md)

**RTL Implementation** · full · [rtl/hbf/hbf_blk_eng.sv L153](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L153) · [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172) · [rtl/hbf/hbf_blk_eng.sv L1223](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1223)

**Verification** · [V-hbf-bad_blocks](../trace/V-hbf-bad_blocks.md) · gap · 6/8 criteria passed · 13 evidence records · [Revalidation · unchanged](../../sdd.html#need/bad_blocks)

- clause/bad_blocks_2527 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_2529 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_5103 · [test/tb/hbf_blk/test_hbf_blk.py::random_traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_5103 · [test/tb/hbf_blk/test_hbf_blk.py::two_lost_pages](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_5213 · [test/tb/hbf_blk/test_hbf_blk.py::random_traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_5213 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_560 · [test/tb/hbf_blk/test_hbf_blk.py::host_levels](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_560 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_560_2 · [test/tb/hbf_blk/test_hbf_blk.py::jobs](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)

### IP-hbf-reduced

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-hbf-reduced](../trace/IP-hbf-reduced.md) → **MA-BLOCK** · primary · SS-BLOCK

[need/reduced · Remember which blocks have retired](../sdd/HBF.md#ip-hbf-reduced)

Check the retirement map and usable capacity before and after a restart. Reject every access to a retired address.

**RTL Implementation** · full · [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172) · [rtl/hbf/hbf_csr.sv L388](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L388)

**Verification** · [V-hbf-reduced](../trace/V-hbf-reduced.md) · gap · 5/6 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#need/reduced)

- clause/reduced_1857 · [test/tb/hbf_csr/test_cmd.py::bist_and_capacity](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/reduced
- clause/reduced_1899 · [test/tb/hbf_csr/test_cmd.py::bist_and_capacity](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/reduced
- clause/reduced_1901 · [test/tb/hbf_csr/test_cmd.py::bist_and_capacity](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/reduced
- clause/reduced_1901 · [test/tb/hbf_csr/test_cmd.py::random_commands](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/reduced
- clause/reduced_1921 · [test/tb/hbf_csr/test_cmd.py::bist_and_capacity](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/reduced
- clause/reduced_3310 · [test/tb/hbf_csr/test_regs.py::state_of_the_hardware](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/reduced

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)
- `rtl/hbf/hbf_csr.sv` → hbf_mgt (enclosing)
