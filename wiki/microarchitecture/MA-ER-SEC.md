# Management erase sequencer

[All plans](index.md) · [MA-ER-SEC in the dashboard](../../index.html#ma/MA-ER-SEC) · Draft · Revision `b45dee3bb17a`

## Micro Architecture Planning

**Interface** · Admin range command

Validate bounds and authorization, enumerate the selected blocks and return a terminal status for the job.

**Control, limits and open checks** · Check adjacent guard regions, cancellation and failure halfway through the selection.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_top.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-admin_erase

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-admin_erase](../trace/IP-hbf-admin_erase.md) → **MA-ER-SEC** · primary · SS-ER-SEC

[need/admin_erase · Erase exactly the requested region](../sdd/HBF.md#ip-hbf-admin_erase)

Remove old data from the selected channel or zone. Check concurrent reads and verify that other regions remain unchanged.

Other plans · [MA-UPDATE](MA-UPDATE.md)

**RTL Implementation** · full · [rtl/hbf/hbf_csr.sv L361](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L361) · [rtl/hbf/hbf_csr_job.sv L147](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_job.sv#L147)

**Verification** · [V-hbf-admin_erase](../trace/V-hbf-admin_erase.md) · pass · 9/9 criteria passed · 14 evidence records · [Revalidation · unchanged](../../sdd.html#need/admin_erase)

- clause/admin_erase_1586 · [test/tb/hbf_blk/test_hbf_blk.py::jobs](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/admin_erase
- clause/admin_erase_1586 · [test/tb/hbf_csr/test_cmd.py::erase](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_erase
- clause/admin_erase_1621 · [test/tb/hbf_blk/test_hbf_blk.py::jobs](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/admin_erase
- clause/admin_erase_1621 · [test/tb/hbf_csr/test_cmd.py::erase_and_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_erase
- clause/admin_erase_1622 · [test/tb/hbf_csr/test_cmd.py::erase](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_erase
- clause/admin_erase_1624 · [test/tb/hbf_csr/test_cmd.py::erase](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_erase
- clause/admin_erase_1624 · [test/tb/hbf_csr/test_cmd.py::random_commands](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_erase
- clause/admin_erase_1625 · [test/tb/hbf_csr/test_cmd.py::erase](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_erase
- clause/admin_erase_1625_2 · [test/tb/hbf_blk/test_hbf_blk.py::jobs](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/admin_erase
- clause/admin_erase_1625_2 · [test/tb/hbf_blk/test_hbf_blk.py::page_0_beside_an_erase](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/admin_erase
- clause/admin_erase_1627 · [test/tb/hbf_csr/test_cmd.py::erase](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_erase
- clause/admin_erase_1627 · [test/tb/hbf_csr/test_cmd.py::erase_and_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_erase
- clause/admin_erase_5267 · [test/tb/hbf_blk/test_hbf_blk.py::jobs](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/admin_erase
- clause/admin_erase_5268 · [test/tb/hbf_wr/test_hbf_wr.py::storm_worn](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/admin_erase

**PnR** · Physical scope for this IP

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_csr.sv` → hbf_mgt (enclosing)
- `rtl/hbf/hbf_csr_job.sv` → hbf_mgt (enclosing)

### IP-hbf-admin_reg

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-admin_reg](../trace/IP-hbf-admin_reg.md) → **MA-ER-SEC** · shared · SS-ER-SEC

[need/admin_reg · Keep both paths to a register consistent](../sdd/HBF.md#ip-hbf-admin_reg)

Compare mainband and sideband access to the same register. Test read-only fields, invalid addresses and the always-on region.

Other plans · [MA-ADMIN](MA-ADMIN.md)

**RTL Implementation** · full · [rtl/hbf/hbf_csr.sv L397](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L397) · [rtl/hbf/hbf_csr_regs.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L132)

**Verification** · [V-hbf-admin_reg](../trace/V-hbf-admin_reg.md) · gap · 5/6 criteria passed · 7 evidence records · [Revalidation · unchanged](../../sdd.html#need/admin_reg)

- clause/admin_reg_1627 · [test/tb/hbf_csr/test_cmd.py::nobody_answers](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_reg
- clause/admin_reg_1933 · [test/tb/hbf_csr/test_regs.py::after_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_reg
- clause/admin_reg_1933 · [test/tb/hbf_csr/test_regs.py::every_bit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_reg
- clause/admin_reg_1941 · [test/tb/hbf_csr/test_regs.py::after_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_reg
- clause/admin_reg_1941 · [test/tb/hbf_csr/test_regs.py::blocks_and_zones](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_reg
- clause/admin_reg_1970 · [test/tb/hbf_csr/test_regs.py::bursts](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_reg
- clause/admin_reg_2926 · [test/tb/hbf_csr/test_regs.py::the_same_register_at_the_same_time](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_reg

**PnR** · Physical scope for this IP

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_csr.sv` → hbf_mgt (enclosing)
- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)
