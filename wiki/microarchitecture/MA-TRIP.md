# Emergency power shutdown

[All plans](index.md) · [MA-TRIP in the dashboard](../../index.html#ma/MA-TRIP) · Draft · Revision `c4862ca03b6b`

## Micro Architecture Planning

**Interface** · Sensor watchdog and power supervisor

Qualify freshness of the temperature samples and route critical or invalid input to the shutdown decision.

**Control, limits and open checks** · Check a stale sample and a cooling failure while traffic is active. Record the time to safe outputs.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_die.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-cattrip

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-hbf-cattrip](../trace/IP-hbf-cattrip.md) → **MA-TRIP** · shared · SS-TRIP

[need/cattrip · Latch a critical temperature alarm](../sdd/HBF.md#ip-hbf-cattrip)

Overheat the base and core dies separately. Check when the alarm rises, how long it stays active and how reset clears it.

Other plans · [MA-THERM](MA-THERM.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_aon.sv L193](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L193) · [rtl/hbf/hbf_therm.sv L89](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L89)

**Verification** · [V-hbf-cattrip](../trace/V-hbf-cattrip.md) · gap · 4/6 criteria passed · 15 evidence records · [Revalidation · unchanged](../../sdd.html#need/cattrip)

- clause/cattrip_3133 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/cattrip
- clause/cattrip_3133 · [test/tb/hbf_csr/test_regs.py::things_that_happen](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/cattrip
- clause/cattrip_3607 · [test/tb/hbf_die/test_rst.py::test_rst_heat](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/cattrip
- clause/cattrip_4649 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/cattrip
- clause/cattrip_814 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/cattrip
- clause/cattrip_814 · [test/tb/hbf_csr/test_regs.py::settings_reach_their_places](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/cattrip

**PnR** · Physical scope for this IP

- [PNR-hbf_die_aon](../trace/PNR-hbf_die_aon.md) · accepted · [Historical accepted · hbf_die_aon_asap7_5000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L67)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_aon.sv` → hbf_die_aon (enclosing)
- `rtl/hbf/hbf_therm.sv` → hbf_mgt (enclosing)

### IP-sys-S13

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-sys-S13](../trace/IP-sys-S13.md) → **MA-TRIP** · primary · SS-TRIP

[sys/S13 · Shut down safely if cooling fails](../sdd/SYS.md#ip-sys-s13)

Remove cooling under load and record the order of throttling, alarms and shutdown.

**RTL Implementation** · partial · [rtl/hbf/hbf_aon.sv L193](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L193) · [rtl/hbf/hbf_therm.sv L112](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L112)

**Verification** · [V-sys-S13](../trace/V-sys-S13.md) · gap · 1/2 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S13)

- therm.closed_loop · [closed_loop](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under sys/S13

**PnR** · Physical scope for this IP

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

- [PNR-package](../trace/PNR-package.md) · separate

Design mapping

- `rtl/hbf/hbf_aon.sv` → hbf_die_aon (enclosing)
- `rtl/hbf/hbf_therm.sv` → hbf_mgt (enclosing)

### IP-sys-S14

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-sys-S14](../trace/IP-sys-S14.md) → **MA-TRIP** · primary · SS-TRIP

[sys/S14 · Handle a missing or stale temperature reading](../sdd/SYS.md#ip-sys-s14)

Stop a sensor or delay its updates and verify that the controller enters the specified safe state.

Other plans · [MA-THERM](MA-THERM.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_aon.sv L183](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L183) · [rtl/hbf/hbf_therm.sv L113](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L113)

**Verification** · [V-sys-S14](../trace/V-sys-S14.md) · gap · 1/2 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S14)

- therm.slow_sensor · [slow_sensor](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under sys/S14

**PnR** · Physical scope for this IP

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

- [PNR-package](../trace/PNR-package.md) · separate

Design mapping

- `rtl/hbf/hbf_aon.sv` → hbf_die_aon (enclosing)
- `rtl/hbf/hbf_therm.sv` → hbf_mgt (enclosing)
