# Reference and identity capture

[All plans](index.md) · [MA-CLK in the dashboard](../../index.html#ma/MA-CLK) · Draft · Revision `4a9b98a2212a`

## Micro Architecture Planning

**Interface** · Clock tree and always-on straps

Sample boot identity in the powered domain. Qualify each downstream clock before releasing its reset.

**Control, limits and open checks** · Check unstable reference, strap changes after sampling and restart while a consumer is held in reset.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_die.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-resets

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-hbf-resets](../trace/IP-hbf-resets.md) → **MA-CLK** · shared · SS-CLK

[need/resets · Protect data across external resets](../sdd/HBF.md#ip-hbf-resets)

Exercise each reset while requests are in flight. Preserve persistent data and keep stale responses out of the next session.

Other plans · [MA-START](MA-START.md)

**RTL Implementation** · full · [rtl/hbf/hbf_rst.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L139) · [rtl/hbf/hbf_rst.sv L215](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L215)

**Verification** · [V-hbf-resets](../trace/V-hbf-resets.md) · gap · 6/7 criteria passed · 18 evidence records · [Revalidation · unchanged](../../sdd.html#need/resets)

- clause/resets_3509 · [test/tb/hbf_blk/test_hbf_blk.py::resets](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/resets
- clause/resets_3524 · [test/tb/hbf_die/test_rst.py::test_rst_pins](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3527 · [test/tb/hbf_die/test_rst.py::test_rst_marks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3527 · [test/tb/hbf_die/test_rst.py::test_rst_twice](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3530 · [test/tb/hbf_die/test_rst.py::test_rst_pins](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3769 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/resets
- clause/resets_3769 · [test/tb/hbf_csr/test_regs.py::things_that_happen](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/resets
- clause/resets_3769 · [test/tb/hbf_die/test_review_rst.py::test_review_100mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3769 · [test/tb/hbf_die/test_review_rst.py::test_review_200mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3769 · [test/tb/hbf_die/test_rst.py::test_rst_clock](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3769 · [test/tb/hbf_die/test_rst.py::test_rst_marks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3769 · [test/tb/hbf_die/test_rst.py::test_rst_random](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_771 · [test/tb/hbf_die/test_rst.py::test_rst_pins](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets

**PnR** · Physical scope for this IP

- [PNR-hbf_die_aon](../trace/PNR-hbf_die_aon.md) · accepted · [Historical accepted · hbf_die_aon_asap7_5000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L67)

### IP-sys-S05

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-sys-S05](../trace/IP-sys-S05.md) → **MA-CLK** · primary · SS-CLK

[sys/S05 · Generate stable clocks from the external reference](../sdd/SYS.md#ip-sys-s05)

Check the input frequency, internal clock conversion and startup behavior before releasing reset.

Other plans · [MA-STA](MA-STA.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_base_die.sv L116](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L116)

**Verification** · [V-sys-S05](../trace/V-sys-S05.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S05)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-sys-S07

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-sys-S07](../trace/IP-sys-S07.md) → **MA-CLK** · primary · SS-CLK

[sys/S07 · Read the boot settings and device identity](../sdd/SYS.md#ip-sys-s07)

Check each strap combination and compare the reported identity with the physical configuration.

**RTL Implementation** · partial · [rtl/hbf/hbf_aon.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L132) · [rtl/hbf/hbf_base_die.sv L43](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L43)

**Verification** · [V-sys-S07](../trace/V-sys-S07.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S07)

**PnR** · Physical scope for this IP

- [PNR-hbf_die_aon](../trace/PNR-hbf_die_aon.md) · accepted · [Historical accepted · hbf_die_aon_asap7_5000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L67)

- [PNR-package](../trace/PNR-package.md) · separate

Design mapping

- `rtl/hbf/hbf_aon.sv` → hbf_die_aon (enclosing)
