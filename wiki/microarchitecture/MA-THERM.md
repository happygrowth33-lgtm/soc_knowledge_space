# Thermal rate control

[All plans](index.md) · [MA-THERM in the dashboard](../../index.html#ma/MA-THERM) · Draft · Revision `061ed1642ede`

## Micro Architecture Planning

**Interface** · Temperature monitor and channel credits

Translate sampled temperature and programmed thresholds to channel limits. Preserve critical indications until safe to clear.

**Control, limits and open checks** · Sweep heating and cooling thresholds and reset a channel while throttled. Measure response delay and redistributed limits.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_channel.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-cattrip

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-hbf-cattrip](../trace/IP-hbf-cattrip.md) → **MA-THERM** · primary · SS-THERM

[need/cattrip · Latch a critical temperature alarm](../sdd/HBF.md#ip-hbf-cattrip)

Overheat the base and core dies separately. Check when the alarm rises, how long it stays active and how reset clears it.

Other plans · [MA-TRIP](MA-TRIP.md)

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

### IP-hbf-heat

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-hbf-heat](../trace/IP-hbf-heat.md) → **MA-THERM** · primary · SS-THERM

[need/heat · Slow traffic as the stack heats up](../sdd/HBF.md#ip-hbf-heat)

Check the rate limits, temperature thresholds and recovery behavior as the stack warms up and cools down.

**RTL Implementation** · full · [rtl/hbf/hbf_therm.sv L84](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L84) · [rtl/hbf/hbf_therm.sv L89](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L89) · [rtl/hbf/hbf_therm.sv L150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L150)

**Verification** · [V-hbf-heat](../trace/V-hbf-heat.md) · gap · 7/11 criteria passed · 17 evidence records · [Revalidation · unchanged](../../sdd.html#need/heat)

- clause/heat_3330 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/heat
- clause/heat_4657 · [test/tb/hbf_csr/test_regs.py::state_of_the_hardware](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/heat
- clause/heat_4659 · [test/tb/hbf_csr/test_route.py::severe](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/heat
- clause/heat_4667 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/heat
- clause/heat_4671 · [test/tb/hbf_boot/test_hbf_therm.py::closed_loop](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/heat
- clause/heat_4679 · [test/tb/hbf_csr/test_route.py::severe](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/heat
- clause/heat_4708 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/heat

**PnR** · Physical scope for this IP

- [PNR-hbf_die_aon](../trace/PNR-hbf_die_aon.md) · accepted · [Historical accepted · hbf_die_aon_asap7_5000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L67)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_therm.sv` → hbf_mgt (enclosing)

### IP-sys-S08

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-sys-S08](../trace/IP-sys-S08.md) → **MA-THERM** · primary · SS-THERM

[sys/S08 · Measure junction temperature accurately](../sdd/SYS.md#ip-sys-s08)

Compare sensor values with a calibrated reference across the supported operating range.

**RTL Implementation** · partial · [rtl/hbf/hbf_aon.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L132) · [rtl/hbf/hbf_base_die.sv L51](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L51)

**Verification** · [V-sys-S08](../trace/V-sys-S08.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S08)

**PnR** · Physical scope for this IP

- [PNR-hbf_die_aon](../trace/PNR-hbf_die_aon.md) · accepted · [Historical accepted · hbf_die_aon_asap7_5000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L67)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_aon.sv` → hbf_die_aon (enclosing)

### IP-sys-S09

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-sys-S09](../trace/IP-sys-S09.md) → **MA-THERM** · primary · SS-THERM

[sys/S09 · Change the traffic rate at the right temperature](../sdd/SYS.md#ip-sys-s09)

Cross each threshold in both directions and verify the selected thermal state and recovery point.

**RTL Implementation** · full · [rtl/hbf/hbf_therm.sv L105](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L105) · [rtl/hbf/hbf_therm.sv L109](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L109)

**Verification** · [V-sys-S09](../trace/V-sys-S09.md) · pass · 5/5 criteria passed · 11 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S09)

- clause/heat_3330 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/heat
- clause/heat_4708 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/heat
- therm.by_hand · [by_hand](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under sys/S09
- therm.reset_values · [reset_values](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under sys/S09
- therm.states · [states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under sys/S09

**PnR** · Physical scope for this IP

- [PNR-hbf_die_aon](../trace/PNR-hbf_die_aon.md) · accepted · [Historical accepted · hbf_die_aon_asap7_5000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L67)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_therm.sv` → hbf_mgt (enclosing)

### IP-sys-S10

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-sys-S10](../trace/IP-sys-S10.md) → **MA-THERM** · primary · SS-THERM

[sys/S10 · Keep the critical alarm active until it is safe to clear](../sdd/SYS.md#ip-sys-s10)

Trip the alarm at each sensor and check the latch and release behavior around reset.

**RTL Implementation** · full · [rtl/hbf/hbf_csr_regs.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L196) · [rtl/hbf/hbf_therm.sv L113](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L113)

**Verification** · [V-sys-S10](../trace/V-sys-S10.md) · pass · 3/3 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S10)

- boot.cattrip_stays · [cattrip_stays](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under sys/S10
- clause/mmio_3137 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/mmio
- therm.by_hand · [by_hand](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under sys/S10

**PnR** · Physical scope for this IP

- [PNR-hbf_die_aon](../trace/PNR-hbf_die_aon.md) · accepted · [Historical accepted · hbf_die_aon_asap7_5000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L67)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)
- `rtl/hbf/hbf_therm.sv` → hbf_mgt (enclosing)

### IP-sys-S11

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-sys-S11](../trace/IP-sys-S11.md) → **MA-THERM** · primary · SS-THERM

[sys/S11 · Apply the configured thermal limits on time](../sdd/SYS.md#ip-sys-s11)

Compare the calculated traffic allowance and update interval with the programmed settings.

**RTL Implementation** · full · [rtl/hbf/hbf_therm.sv L105](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L105) · [rtl/hbf/hbf_therm.sv L150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L150)

**Verification** · [V-sys-S11](../trace/V-sys-S11.md) · pass · 2/2 criteria passed · 2 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S11)

- therm.arithmetic · [arithmetic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under sys/S11
- therm.periods · [periods](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under sys/S11

**PnR** · Physical scope for this IP

- [PNR-hbf_die_aon](../trace/PNR-hbf_die_aon.md) · accepted · [Historical accepted · hbf_die_aon_asap7_5000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L67)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_therm.sv` → hbf_mgt (enclosing)

### IP-sys-S12

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-sys-S12](../trace/IP-sys-S12.md) → **MA-THERM** · primary · SS-THERM

[sys/S12 · Rebalance traffic limits after a channel reset](../sdd/SYS.md#ip-sys-s12)

Reset one channel under load and verify the new allowance across the remaining channels.

**RTL Implementation** · full · [rtl/hbf/hbf_therm.sv L150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L150)

**Verification** · [V-sys-S12](../trace/V-sys-S12.md) · pass · 1/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S12)

- therm.fair · [fair](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under sys/S12

**PnR** · Physical scope for this IP

- [PNR-hbf_die_aon](../trace/PNR-hbf_die_aon.md) · accepted · [Historical accepted · hbf_die_aon_asap7_5000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L67)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_therm.sv` → hbf_mgt (enclosing)

### IP-sys-S14

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-sys-S14](../trace/IP-sys-S14.md) → **MA-THERM** · shared · SS-THERM

[sys/S14 · Handle a missing or stale temperature reading](../sdd/SYS.md#ip-sys-s14)

Stop a sensor or delay its updates and verify that the controller enters the specified safe state.

Other plans · [MA-TRIP](MA-TRIP.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_aon.sv L183](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L183) · [rtl/hbf/hbf_therm.sv L113](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L113)

**Verification** · [V-sys-S14](../trace/V-sys-S14.md) · gap · 1/2 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S14)

- therm.slow_sensor · [slow_sensor](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under sys/S14

**PnR** · Physical scope for this IP

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

- [PNR-package](../trace/PNR-package.md) · separate

Design mapping

- `rtl/hbf/hbf_aon.sv` → hbf_die_aon (enclosing)
- `rtl/hbf/hbf_therm.sv` → hbf_mgt (enclosing)
