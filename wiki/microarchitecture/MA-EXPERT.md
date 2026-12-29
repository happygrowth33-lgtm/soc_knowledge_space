# Expert compute tile

[All plans](index.md) · [MA-EXPERT in the dashboard](../../index.html#ma/MA-EXPERT) · Draft · Revision `b593e16043d2`

## Micro Architecture Planning

**Interface** · Job record, activation and weight buffers

Translate the expert shape into local storage needs and reject oversized records before loading weights.

**Control, limits and open checks** · Sweep token count, expert count and activation width at the 75.5 Mbit boundary.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/engine.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-npu-R3

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R3](../trace/IP-npu-R3.md) → **MA-EXPERT** · shared · SS-TILES

[npu/R3 · Run both models on the same hardware and firmware](../sdd/NPU.md#ip-npu-r3)

Use one RTL configuration and firmware build. Compare each model’s output with its reference.

Other plans · [MA-CONFIG](MA-CONFIG.md)

**RTL Implementation** · partial · [rtl/soc/ctl_tile.sv L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ctl_tile.sv#L92)

**Verification** · [V-npu-R3](../trace/V-npu-R3.md) · blocked · 0/2 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R3)

**PnR** · Physical scope for this IP

- [PNR-software](../trace/PNR-software.md) · separate

### IP-npu-R4

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-EXEC](../trace/SS-EXEC.md) → [IP-npu-R4](../trace/IP-npu-R4.md) → **MA-EXPERT** · primary · SS-TILES

[npu/R4 · Support the required expert shapes](../sdd/NPU.md#ip-npu-r4)

Sweep expert count, activation width and token count. Reject a configuration that exceeds the 75.5 Mbit budget.

**RTL Implementation** · partial · [rtl/engine/expert_engine.sv L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/engine/expert_engine.sv#L129) · [rtl/soc/eng_adapter.sv L126](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter.sv#L126)

**Verification** · [V-npu-R4](../trace/V-npu-R4.md) · gap · 0/7 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R4)

**PnR** · Physical scope for this IP

- [PNR-npu_disp](../trace/PNR-npu_disp.md) · accepted · [Historical accepted · npu_disp_asap7_1000_cg_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L81)

- [PNR-pe_group_fp4](../trace/PNR-pe_group_fp4.md) · accepted · [Historical accepted · pe_group_fp4_asap7_1000_v2](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L94)

- [PNR-system](../trace/PNR-system.md) · separate
