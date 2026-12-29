# Power sequencing

[All plans](index.md) · [MA-RAILS in the dashboard](../../index.html#ma/MA-RAILS) · Draft · Revision `e826bc9e8984`

## Micro Architecture Planning

**Interface** · Supply monitors and reset release

Qualify rail status and reference stability in the always-on domain before enabling switchable logic.

**Control, limits and open checks** · Exercise a brownout at every enable boundary. Specify the safe outputs until all required supplies recover.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_die.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-power_up

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-hbf-power_up](../trace/IP-hbf-power_up.md) → **MA-RAILS** · shared · SS-RAILS

[need/power_up · Bring each channel to Ready](../sdd/HBF.md#ip-hbf-power_up)

Apply power, clocks and resets in order. Hold traffic until the channel and link have both completed startup.

Other plans · [MA-START](MA-START.md) · [MA-LINK-STATE](MA-LINK-STATE.md)

**RTL Implementation** · full · [rtl/hbf/hbf_aon.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L160) · [rtl/hbf/hbf_boot.sv L614](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L614) · [rtl/hbf/hbf_rst.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L139)

**Verification** · [V-hbf-power_up](../trace/V-hbf-power_up.md) · blocked · 4/10 criteria passed · 10 evidence records · [Revalidation · required](../../sdd.html#need/power_up)

- clause/power_up_3494 · [test/tb/hbf_die/test_review_rst.py::test_review_100mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/power_up
- clause/power_up_3494 · [test/tb/hbf_die/test_rst.py::test_rst_pins](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/power_up
- clause/power_up_3607 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/power_up
- clause/power_up_3629 · [test/tb/hbf_die/test_review_rst.py::test_review_100mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/power_up
- clause/power_up_3629 · [test/tb/hbf_die/test_review_rst.py::test_review_200mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/power_up
- clause/power_up_3629 · [test/tb/hbf_die/test_rst.py::test_rst_tables](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/power_up
- clause/power_up_983 · [test/tb/hbf_die/test_rst.py::test_rst_types](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/power_up

**PnR** · Physical scope for this IP

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · accepted · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

- [PNR-hbf_die_aon](../trace/PNR-hbf_die_aon.md) · accepted · [Historical accepted · hbf_die_aon_asap7_5000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L67)

Design mapping

- `rtl/hbf/hbf_aon.sv` → hbf_die_aon (enclosing)
- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-sys-S01

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-sys-S01](../trace/IP-sys-S01.md) → **MA-RAILS** · primary · SS-RAILS

[sys/S01 · Start each power rail in the right order](../sdd/SYS.md#ip-sys-s01)

Measure the start of every voltage ramp relative to the other rails and reset signals.

**RTL Implementation** · partial · [rtl/hbf/hbf_aon.sv L193](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L193) · [rtl/hbf/hbf_base_die.sv L116](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L116)

**Verification** · [V-sys-S01](../trace/V-sys-S01.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S01)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

Design mapping

- `rtl/hbf/hbf_aon.sv` → hbf_die_aon (enclosing)

### IP-sys-S02

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-sys-S02](../trace/IP-sys-S02.md) → **MA-RAILS** · primary · SS-RAILS

[sys/S02 · Control how quickly voltage changes](../sdd/SYS.md#ip-sys-s02)

Measure the slope of each rail during startup and shutdown at the allowed load extremes.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-sys-S02](../trace/V-sys-S02.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S02)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-sys-S03

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-sys-S03](../trace/IP-sys-S03.md) → **MA-RAILS** · primary · SS-RAILS

[sys/S03 · Keep the rails within their limits during shutdown](../sdd/SYS.md#ip-sys-s03)

Check the voltage differences between rails as they fall and verify the shutdown sequence.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-sys-S03](../trace/V-sys-S03.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S03)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-sys-S04

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-sys-S04](../trace/IP-sys-S04.md) → **MA-RAILS** · primary · SS-RAILS

[sys/S04 · Isolate the high-voltage monitor pins](../sdd/SYS.md#ip-sys-s04)

Verify the pin voltages and isolation while the associated power domains switch on and off.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-sys-S04](../trace/V-sys-S04.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S04)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-sys-S06

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-sys-S06](../trace/IP-sys-S06.md) → **MA-RAILS** · primary · SS-RAILS

[sys/S06 · Handle a brief drop in supply voltage](../sdd/SYS.md#ip-sys-s06)

Inject a brownout, block reverse current and verify a clean recovery without stale commands.

**RTL Implementation** · partial · [rtl/hbf/hbf_rst.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L139) · [rtl/hbf/hbf_sync_iso.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_sync_iso.sv#L1)

**Verification** · [V-sys-S06](../trace/V-sys-S06.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S06)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate
