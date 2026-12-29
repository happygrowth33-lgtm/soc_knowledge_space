# UCIe link control

[All plans](index.md) · [MA-LINK-STATE in the dashboard](../../index.html#ma/MA-LINK-STATE) · Draft · Revision `bdd74515fdc1`

## Micro Architecture Planning

**Interface** · Adapter LSM and physical partner

Read capabilities, negotiate a common format and gate traffic on agreement at both ends.

**Control, limits and open checks** · Test asymmetric reset, training timeout, retraining and low-power refusal. Check session continuity explicitly.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/ucie_adapter.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-phy

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-hbf-phy](../trace/IP-hbf-phy.md) → **MA-LINK-STATE** · primary · SS-LINK-STATE

[need/phy · Verify the physical 64-lane link](../sdd/HBF.md#ip-hbf-phy)

Check the UCIe-A interface on a physical link, including training, lane repair, signaling and electrical limits.

**RTL Implementation** · deferred · [rtl/ucie/ucie_logphy.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_logphy.sv#L1)

**Verification** · [V-hbf-phy](../trace/V-hbf-phy.md) · deferred · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#need/phy)

**PnR** · Physical scope for this IP

- [PNR-phy](../trace/PNR-phy.md) · separate

### IP-hbf-power_up

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-hbf-power_up](../trace/IP-hbf-power_up.md) → **MA-LINK-STATE** · shared · SS-LINK-STATE

[need/power_up · Bring each channel to Ready](../sdd/HBF.md#ip-hbf-power_up)

Apply power, clocks and resets in order. Hold traffic until the channel and link have both completed startup.

Other plans · [MA-START](MA-START.md) · [MA-RAILS](MA-RAILS.md)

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

### IP-ucie-1004

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-1004](../trace/IP-ucie-1004.md) → **MA-LINK-STATE** · primary · SS-LINK-STATE

[ucie/1004 · Handle a link partner that does not respond](../sdd/UCIe.md#ip-ucie-1004)

Change which side advertises first, delay the reply and check the timeout and recovery behavior.

**RTL Implementation** · full · [rtl/ucie/ucie_adapter_lsm.sv L168](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L168) · [rtl/ucie/ucie_adapter_lsm.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L170)

**Verification** · [V-ucie-1004](../trace/V-ucie-1004.md) · pass · 1/1 criteria passed · 4 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/1004)

- clause/ucie_1004 · [bring_up](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/1004
- clause/ucie_1004 · [garbled_capabilities](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/1004
- clause/ucie_1004 · [no_answer](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/1004
- clause/ucie_1004 · [sideband_losses](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/1004

**PnR** · Physical scope for this IP

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · clock tree · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

Design mapping

- `rtl/ucie/ucie_adapter_lsm.sv` → ucie_adapter_wrap (enclosing)

### IP-ucie-1012

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-1012](../trace/IP-ucie-1012.md) → **MA-LINK-STATE** · primary · SS-LINK-STATE

[ucie/1012 · Read the link capabilities](../sdd/UCIe.md#ip-ucie-1012)

Compare the link’s advertised capabilities with the configuration that firmware discovers and the mode the endpoints select.

**RTL Implementation** · unknown · [rtl/ucie/ucie_adapter_pkg.sv L181](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_pkg.sv#L181)

**Verification** · [V-ucie-1012](../trace/V-ucie-1012.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/1012)

**PnR** · Physical scope for this IP

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · clock tree · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-ucie-1064

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-1064](../trace/IP-ucie-1064.md) → **MA-LINK-STATE** · primary · SS-LINK-STATE

[ucie/1064 · Wait until both ends are ready](../sdd/UCIe.md#ip-ucie-1064)

Hold one partner in startup and send an early request. The link must neither accept it too soon nor leave it waiting forever.

Other plans · [MA-START](MA-START.md)

**RTL Implementation** · full · [rtl/link/hbf_link_cfg.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L132) · [rtl/ucie/ucie_adapter_lsm.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L196)

**Verification** · [V-ucie-1064](../trace/V-ucie-1064.md) · blocked · 0/1 criteria passed · 1 evidence records · [Revalidation · required](../../sdd.html#ucie/1064)

- clause/ucie_1064 · [starts](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/1064

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · clock tree · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

Design mapping

- `rtl/ucie/ucie_adapter_lsm.sv` → ucie_adapter_wrap (enclosing)

### IP-ucie-971

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-971](../trace/IP-ucie-971.md) → **MA-LINK-STATE** · primary · SS-LINK-STATE

[ucie/971 · Recover when either end of the link disconnects](../sdd/UCIe.md#ip-ucie-971)

Drop each end in turn. Both partners must report the disconnect and resume without accepting stale data.

Other plans · [MA-FAULT](MA-FAULT.md)

**RTL Implementation** · full · [rtl/link/hbf_link_cfg.sv L140](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L140) · [rtl/ucie/ucie_adapter_lsm.sv L119](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L119)

**Verification** · [V-ucie-971](../trace/V-ucie-971.md) · pass · 1/1 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/971)

- clause/ucie_971 · [link_error](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/971
- clause/ucie_971 · [link_lost/state=0](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/971
- clause/ucie_971 · [link_lost/state=10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/971
- clause/ucie_971 · [link_lost/state=12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/971
- clause/ucie_971 · [link_lost/state=9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/971
- clause/ucie_971 · [partner_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/971

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · clock tree · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

Design mapping

- `rtl/ucie/ucie_adapter_lsm.sv` → ucie_adapter_wrap (enclosing)

### IP-ucie-995

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-995](../trace/IP-ucie-995.md) → **MA-LINK-STATE** · primary · SS-LINK-STATE

[ucie/995 · Agree on the same streaming format](../sdd/UCIe.md#ip-ucie-995)

Both partners must advertise and select Streaming Format 6 before exchanging HBF traffic.

Other plans · [MA-PROFILE](MA-PROFILE.md)

**RTL Implementation** · full · [rtl/ucie/ucie_adapter_lsm.sv L252](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L252) · [rtl/ucie/ucie_adapter_pkg.sv L178](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_pkg.sv#L178) · [rtl/ucie/ucie_adapter_pkg.sv L182](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_pkg.sv#L182)

**Verification** · [V-ucie-995](../trace/V-ucie-995.md) · pass · 1/1 criteria passed · 4 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/995)

- clause/ucie_995 · [bring_up](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/995
- clause/ucie_995 · [no_answer](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/format6.json) · pass · evaluated under ucie/995
- clause/ucie_995 · [no_answer](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/995
- clause/ucie_995 · [no_answer](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/stream.json) · pass · evaluated under ucie/995

**PnR** · Physical scope for this IP

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · clock tree · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

Design mapping

- `rtl/ucie/ucie_adapter_lsm.sv` → ucie_adapter_wrap (enclosing)

### IP-ucie-999

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-999](../trace/IP-ucie-999.md) → **MA-LINK-STATE** · primary · SS-LINK-STATE

[ucie/999 · Keep a session intact during retraining](../sdd/UCIe.md#ip-ucie-999)

Start retraining with traffic in flight. Check that each outstanding transaction completes once or reports an explicit failure.

**RTL Implementation** · full · [rtl/ucie/ucie_adapter_lsm.sv L283](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L283) · [rtl/ucie/ucie_adapter_lsm.sv L289](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L289)

**Verification** · [V-ucie-999](../trace/V-ucie-999.md) · pass · 1/1 criteria passed · 3 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/999)

- clause/ucie_999 · [retrain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/999
- clause/ucie_999 · [retrain_and_losses](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999
- clause/ucie_999 · [retrain_any_time](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999

**PnR** · Physical scope for this IP

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · clock tree · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

Design mapping

- `rtl/ucie/ucie_adapter_lsm.sv` → ucie_adapter_wrap (enclosing)

### IP-ucie-999_3

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-999_3](../trace/IP-ucie-999_3.md) → **MA-LINK-STATE** · primary · SS-LINK-STATE

[ucie/999_3 · Enter or decline a low-power state safely](../sdd/UCIe.md#ip-ucie-999_3)

Request L1 and L2 under load. Check the response and verify that neither partner loses track of outstanding traffic.

**RTL Implementation** · absent · [rtl/ucie/ucie_adapter_lsm.sv L144](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L144)

**Verification** · [V-ucie-999_3](../trace/V-ucie-999_3.md) · gap · 0/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/999_3)

- clause/ucie_999_3 · [power_states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999_3

**PnR** · Physical scope for this IP

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · clock tree · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.
