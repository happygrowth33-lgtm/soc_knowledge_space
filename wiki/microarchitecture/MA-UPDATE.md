# Firmware and data protection

[All plans](index.md) · [MA-UPDATE in the dashboard](../../index.html#ma/MA-UPDATE) · Draft · Revision `eb357fbdef04`

## Micro Architecture Planning

**Interface** · Image staging and storage policy

Validate an image before switching the active slot. Apply the chosen protection policy to persistent model data.

**Control, limits and open checks** · Interrupt activation and check fallback. Confirm the intended protection after power removal.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_top.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-admin_erase

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-admin_erase](../trace/IP-hbf-admin_erase.md) → **MA-UPDATE** · shared · SS-UPDATE

[need/admin_erase · Erase exactly the requested region](../sdd/HBF.md#ip-hbf-admin_erase)

Remove old data from the selected channel or zone. Check concurrent reads and verify that other regions remain unchanged.

Other plans · [MA-ER-SEC](MA-ER-SEC.md)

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

### IP-hbf-firmware

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-hbf-firmware](../trace/IP-hbf-firmware.md) → **MA-UPDATE** · primary · SS-UPDATE

[need/firmware · Update device firmware safely](../sdd/HBF.md#ip-hbf-firmware)

If downloads are supported, check image transfer, activation and recovery after an interruption. Record the product’s support decision.

**RTL Implementation** · deferred · No reviewed RTL location

**Verification** · [V-hbf-firmware](../trace/V-hbf-firmware.md) · deferred · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#need/firmware)

**PnR** · Physical scope for this IP

- [PNR-optional](../trace/PNR-optional.md) · separate

### IP-hbf-security

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-hbf-security](../trace/IP-hbf-security.md) → **MA-UPDATE** · primary · SS-UPDATE

[need/security · Apply the selected data protection features](../sdd/HBF.md#ip-hbf-security)

Check access to keys, startup erase and completion reporting for the features selected for this product.

**RTL Implementation** · deferred · No reviewed RTL location

**Verification** · [V-hbf-security](../trace/V-hbf-security.md) · deferred · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#need/security)

**PnR** · Physical scope for this IP

- [PNR-optional](../trace/PNR-optional.md) · separate

### IP-sys-S22

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S22](../trace/IP-sys-S22.md) → **MA-UPDATE** · primary · SS-UPDATE

[sys/S22 · Activate only a verified firmware image](../sdd/SYS.md#ip-sys-s22)

Check image validation and recovery when an update fails or power is interrupted.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-sys-S22](../trace/V-sys-S22.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S22)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-sys-S24

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S24](../trace/IP-sys-S24.md) → **MA-UPDATE** · primary · SS-UPDATE

[sys/S24 · Protect model data when power is removed](../sdd/SYS.md#ip-sys-s24)

Check the selected persistence and erase policy before the host can read from the device again.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-sys-S24](../trace/V-sys-S24.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S24)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate
