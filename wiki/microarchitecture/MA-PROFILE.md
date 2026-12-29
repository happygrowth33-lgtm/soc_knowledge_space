# HBF streaming profile

[All plans](index.md) · [MA-PROFILE in the dashboard](../../index.html#ma/MA-PROFILE) · Draft · Revision `780bbdab7c4d`

## Micro Architecture Planning

**Interface** · Partner advertisement and protocol selection

Select Streaming Format 6 only on mutual advertisement. Check each selected field against the HBF profile.

**Control, limits and open checks** · Reject unsupported combinations before allowing payload traffic. Retain the negotiated values for diagnosis.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/ucie.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-ucie-3366.1

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-3366.1](../trace/IP-ucie-3366.1.md) → **MA-PROFILE** · primary · SS-PROFILE

[ucie/3366.1 · Exchange the first HBF Sync message](../sdd/UCIe.md#ip-ucie-3366.1)

After profile negotiation, verify that both ends send and recognize Sync before normal traffic starts.

**RTL Implementation** · absent · [rtl/link/hbf_link_cfg.sv L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L129) · [rtl/link/hbf_link_core.sv L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L10)

**Verification** · [V-ucie-3366.1](../trace/V-ucie-3366.1.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/3366.1)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-missing](../trace/PNR-missing.md) · separate

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · clock tree · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

### IP-ucie-3366.2

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-3366.2](../trace/IP-ucie-3366.2.md) → **MA-PROFILE** · primary · SS-PROFILE

[ucie/3366.2 · Keep all eight SYNC bits intact](../sdd/UCIe.md#ip-ucie-3366.2)

Toggle each bit across message boundaries and compare the reconstructed value at the receiver.

**RTL Implementation** · absent · [rtl/link/hbf_link_cfg.sv L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L129) · [rtl/link/hbf_link_core.sv L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L10)

**Verification** · [V-ucie-3366.2](../trace/V-ucie-3366.2.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/3366.2)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-missing](../trace/PNR-missing.md) · separate

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · clock tree · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

### IP-ucie-3366.3

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-3366.3](../trace/IP-ucie-3366.3.md) → **MA-PROFILE** · primary · SS-PROFILE

[ucie/3366.3 · Carry all nine USER bits](../sdd/UCIe.md#ip-ucie-3366.3)

Change one USER bit at a time and check it on the receiving side for every applicable message.

**RTL Implementation** · partial · [rtl/link/hbf_link_core.sv L126](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L126) · [rtl/link/hbf_link_tx.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_tx.sv#L118)

**Verification** · [V-ucie-3366.3](../trace/V-ucie-3366.3.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/3366.3)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-missing](../trace/PNR-missing.md) · separate

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · clock tree · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

### IP-ucie-3366.4

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-3366.4](../trace/IP-ucie-3366.4.md) → **MA-PROFILE** · primary · SS-PROFILE

[ucie/3366.4 · Preserve the full 14-bit transaction ID](../sdd/UCIe.md#ip-ucie-3366.4)

Exercise all ID bits and reuse the same number on different ports. Each response must match the correct request.

**RTL Implementation** · partial · [rtl/link/hbf_link_core.sv L123](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L123) · [rtl/link/hbf_link_core.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L160)

**Verification** · [V-ucie-3366.4](../trace/V-ucie-3366.4.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/3366.4)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-missing](../trace/PNR-missing.md) · separate

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · clock tree · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

### IP-ucie-3366.5

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-3366.5](../trace/IP-ucie-3366.5.md) → **MA-PROFILE** · primary · SS-PROFILE

[ucie/3366.5 · Agree on how to signal a link error](../sdd/UCIe.md#ip-ucie-3366.5)

Confirm the HBF error encoding with an independent partner before assigning any reserved value.

**RTL Implementation** · absent · [rtl/link/hbf_link_core.sv L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L10) · [rtl/link/hbf_link_core.sv L193](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L193)

**Verification** · [V-ucie-3366.5](../trace/V-ucie-3366.5.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/3366.5)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-missing](../trace/PNR-missing.md) · separate

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · clock tree · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

### IP-ucie-995

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-995](../trace/IP-ucie-995.md) → **MA-PROFILE** · shared · SS-PROFILE

[ucie/995 · Agree on the same streaming format](../sdd/UCIe.md#ip-ucie-995)

Both partners must advertise and select Streaming Format 6 before exchanging HBF traffic.

Other plans · [MA-LINK-STATE](MA-LINK-STATE.md)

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
