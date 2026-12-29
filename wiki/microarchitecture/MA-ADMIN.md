# Management register file

[All plans](index.md) · [MA-ADMIN in the dashboard](../../index.html#ma/MA-ADMIN) · Draft · Revision `9c12ca6c83a0`

## Micro Architecture Planning

**Interface** · CSR, sideband and always-on domain

Decode channel, register and access mode once for both host paths. Return the value from the owning domain.

**Control, limits and open checks** · Compare readback after interleaved writes and a power transition. Specify which fields survive reset.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_top.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-admin_feature

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-admin_feature](../trace/IP-hbf-admin_feature.md) → **MA-ADMIN** · primary · SS-ADMIN

[need/admin_feature · Read back the features firmware selects](../sdd/HBF.md#ip-hbf-admin_feature)

A supported setting must read back correctly. Reject unsupported values and preserve the previous setting.

**RTL Implementation** · full · [rtl/hbf/hbf_csr.sv L349](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L349) · [rtl/hbf/hbf_csr.sv L355](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L355)

**Verification** · [V-hbf-admin_feature](../trace/V-hbf-admin_feature.md) · pass · 6/6 criteria passed · 7 evidence records · [Revalidation · unchanged](../../sdd.html#need/admin_feature)

- clause/admin_feature_1488 · [test/tb/hbf_csr/test_cmd.py::unknown](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_feature
- clause/admin_feature_1495 · [test/tb/hbf_csr/test_cmd.py::random_commands](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_feature
- clause/admin_feature_1495 · [test/tb/hbf_csr/test_regs.py::features](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_feature
- clause/admin_feature_1520 · [test/tb/hbf_csr/test_regs.py::features](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_feature
- clause/admin_feature_1521 · [test/tb/hbf_csr/test_regs.py::features](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_feature
- clause/admin_feature_1522 · [test/tb/hbf_csr/test_regs.py::features](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_feature
- clause/admin_feature_1565 · [test/tb/hbf_csr/test_regs.py::features](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_feature

**PnR** · Physical scope for this IP

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_csr.sv` → hbf_mgt (enclosing)

### IP-hbf-admin_reg

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-admin_reg](../trace/IP-hbf-admin_reg.md) → **MA-ADMIN** · primary · SS-ADMIN

[need/admin_reg · Keep both paths to a register consistent](../sdd/HBF.md#ip-hbf-admin_reg)

Compare mainband and sideband access to the same register. Test read-only fields, invalid addresses and the always-on region.

Other plans · [MA-ER-SEC](MA-ER-SEC.md)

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

### IP-hbf-always_on

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-hbf-always_on](../trace/IP-hbf-always_on.md) → **MA-ADMIN** · primary · SS-ADMIN

[need/always_on · Keep essential registers available during power changes](../sdd/HBF.md#ip-hbf-always_on)

Read the always-on registers before and after power transitions. Check which values reset and which must survive.

**RTL Implementation** · full · [rtl/hbf/hbf_aon.sv L124](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L124) · [rtl/hbf/hbf_aon.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L160)

**Verification** · [V-hbf-always_on](../trace/V-hbf-always_on.md) · gap · 1/9 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#need/always_on)

- clause/always_on_2926 · [test/tb/hbf_csr/test_regs.py::always_on](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/always_on

**PnR** · Physical scope for this IP

- [PNR-hbf_die_aon](../trace/PNR-hbf_die_aon.md) · accepted · [Historical accepted · hbf_die_aon_asap7_5000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L67)

Design mapping

- `rtl/hbf/hbf_aon.sv` → hbf_die_aon (enclosing)

### IP-hbf-mmio

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-mmio](../trace/IP-hbf-mmio.md) → **MA-ADMIN** · primary · SS-ADMIN

[need/mmio · Let firmware configure and inspect each channel](../sdd/HBF.md#ip-hbf-mmio)

Check register addresses, reset values, read and write permissions, reserved bits and side effects.

**RTL Implementation** · full · [rtl/hbf/hbf_csr.sv L514](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L514) · [rtl/hbf/hbf_csr_regs.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L132) · [rtl/hbf/hbf_csr_regs.sv L228](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L228)

**Verification** · [V-hbf-mmio](../trace/V-hbf-mmio.md) · pass · 15/15 criteria passed · 38 evidence records · [Revalidation · unchanged](../../sdd.html#need/mmio)

- clause/mmio_2882 · [test/tb/hbf_csr/test_regs.py::after_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_2882 · [test/tb/hbf_csr/test_regs.py::every_bit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_2926 · [test/tb/hbf_csr/test_regs.py::every_bit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_2954 · [test/tb/hbf/test_hbf_read.py::long_list](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/mmio
- clause/mmio_2954 · [test/tb/hbf/test_hbf_read.py::single_reads_outstanding](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3033 · [test/tb/hbf_blk/test_hbf_blk.py::settings_at_any_moment](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3033 · [test/tb/hbf_csr/test_regs.py::read_settings_wait](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3033 · [test/tb/hbf_csr/test_route.py::settings_under_traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3038 · [test/tb/hbf_csr/test_regs.py::every_bit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3038 · [test/tb/hbf_csr/test_regs.py::features](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3082 · [test/tb/hbf_csr/test_cmd.py::stop](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3082 · [test/tb/hbf_csr/test_route.py::on_and_off](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3094 · [test/tb/hbf_csr/test_regs.py::state_of_the_hardware](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3111 · [test/tb/hbf_csr/test_cmd.py::reset_command](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3130 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3130 · [test/tb/hbf_csr/test_regs.py::state_of_the_hardware](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3137 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3189 · [test/tb/hbf_csr/test_regs.py::after_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3266 · [test/tb/hbf_csr/test_regs.py::settings_reach_their_places](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3320 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3770 · [test/tb/hbf_csr/test_regs.py::things_that_happen](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3770 · [test/tb/hbf_die/test_review_rst.py::test_review_100mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3770 · [test/tb/hbf_die/test_review_rst.py::test_review_200mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/mmio
- clause/mmio_5171 · [test/tb/hbf_wr/test_hbf_wr.py::late](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/mmio
- clause/mmio_5171 · [test/tb/hbf_wr/test_hbf_wr.py::late_long](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/mmio

**PnR** · Physical scope for this IP

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_csr.sv` → hbf_mgt (enclosing)
- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)

### IP-hbf-sideband

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-sideband](../trace/IP-hbf-sideband.md) → **MA-ADMIN** · primary · SS-ADMIN

[need/sideband · Read and write registers over the sideband](../sdd/HBF.md#ip-hbf-sideband)

Check the channel and address of every request. Return errors and completions in the right order and identify which side owns each mailbox.

**RTL Implementation** · partial · [rtl/hbf/hbf_sbreg.sv L113](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_sbreg.sv#L113) · [rtl/hbf/hbf_sbreg.sv L259](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_sbreg.sv#L259)

**Verification** · [V-hbf-sideband](../trace/V-hbf-sideband.md) · gap · 2/5 criteria passed · 2 evidence records · [Revalidation · unchanged](../../sdd.html#need/sideband)

- clause/sideband_2598 · [test/tb/hbf_die/test_parts.py::test_parts_sideband](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/sideband
- clause/sideband_2619 · [test/tb/hbf_die/test_parts.py::test_parts_sideband](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/sideband

**PnR** · Physical scope for this IP

- [PNR-hbf_sbreg](../trace/PNR-hbf_sbreg.md) · accepted · [Historical accepted · hbf_sbreg_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L47)

- [PNR-hbf_sbreg_host](../trace/PNR-hbf_sbreg_host.md) · accepted · [Historical accepted · hbf_sbreg_host_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L75)

Design mapping

- `rtl/hbf/hbf_sbreg.sv` → hbf_sbreg (block)

### IP-hbf-types

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-hbf-types](../trace/IP-hbf-types.md) → **MA-ADMIN** · shared · SS-ADMIN

[need/types · Send each command to the right destination](../sdd/HBF.md#ip-hbf-types)

Use AxUSER to distinguish flash, scratchpad and management requests. Return the correct type and report unsupported values.

Other plans · [MA-CHANNEL](MA-CHANNEL.md) · [MA-LINK-DATA](MA-LINK-DATA.md) · [MA-READ-AXI](MA-READ-AXI.md) · [MA-WR-COLLECT](MA-WR-COLLECT.md)

**RTL Implementation** · full · [rtl/hbf/hbf_route.sv L270](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_route.sv#L270) · [rtl/hbf/hbf_route.sv L386](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_route.sv#L386) · [rtl/hbf/hbf_wr_ans.sv L389](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_ans.sv#L389)

**Verification** · [V-hbf-types](../trace/V-hbf-types.md) · gap · 6/7 criteria passed · 7 evidence records · [Revalidation · unchanged](../../sdd.html#need/types)

- clause/types_1379 · [test/tb/hbf_csr/test_route.py::flash_alone](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/types
- clause/types_1380 · [test/tb/hbf_csr/test_cmd.py::unknown](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/types
- clause/types_1381 · [test/tb/hbf_csr/test_route.py::mixed](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/types
- clause/types_1382 · [test/tb/hbf_csr/test_cmd.py::unknown](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/types
- clause/types_1388 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/types
- clause/types_1414 · [test/tb/hbf_wr/test_hbf_wr.py::fields](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/types

**PnR** · Physical scope for this IP

- [PNR-hbf_route](../trace/PNR-hbf_route.md) · accepted · [Historical accepted · hbf_route_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L39)

- [PNR-hbf_wr_ctl](../trace/PNR-hbf_wr_ctl.md) · accepted · [Historical accepted · hbf_wr_ctl_asap7_1000_cg_v2_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L41) · Check the write directory connections and timing.

Design mapping

- `rtl/hbf/hbf_route.sv` → hbf_route (block)
- `rtl/hbf/hbf_wr_ans.sv` → hbf_wr_ctl (enclosing)
