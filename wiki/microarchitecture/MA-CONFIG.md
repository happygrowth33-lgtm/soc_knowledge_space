# Job table dispatch

[All plans](index.md) · [MA-CONFIG in the dashboard](../../index.html#ma/MA-CONFIG) · Draft · Revision `508a193be8c2`

## Micro Architecture Planning

**Interface** · Firmware compiler and controller

Represent each model as table records with dimensions and buffer selections. Check record bounds before issue.

**Control, limits and open checks** · Mix long and short requests and switch model tables at a defined job boundary.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/soc.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-npu-R22

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R22](../trace/IP-npu-R22.md) → **MA-CONFIG** · shared · SS-CONFIG

[npu/R22 · Keep model outputs on the chip](../sdd/NPU.md#ip-npu-r22)

Check the 64 B host command format and ensure that logits stay on the chip during normal work, failures and retries.

Other plans · [MA-HOST](MA-HOST.md)

**RTL Implementation** · partial · No reviewed RTL location

**Verification** · [V-npu-R22](../trace/V-npu-R22.md) · gap · 0/2 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R22)

**PnR** · Physical scope for this IP

- [PNR-software](../trace/PNR-software.md) · separate

### IP-npu-R3

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R3](../trace/IP-npu-R3.md) → **MA-CONFIG** · primary · SS-CONFIG

[npu/R3 · Run both models on the same hardware and firmware](../sdd/NPU.md#ip-npu-r3)

Use one RTL configuration and firmware build. Compare each model’s output with its reference.

Other plans · [MA-EXPERT](MA-EXPERT.md)

**RTL Implementation** · partial · [rtl/soc/ctl_tile.sv L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ctl_tile.sv#L92)

**Verification** · [V-npu-R3](../trace/V-npu-R3.md) · blocked · 0/2 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R3)

**PnR** · Physical scope for this IP

- [PNR-software](../trace/PNR-software.md) · separate

### IP-npu-R7

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-EXEC](../trace/SS-EXEC.md) → [IP-npu-R7](../trace/IP-npu-R7.md) → **MA-CONFIG** · primary · SS-CONFIG

[npu/R7 · Run short and long requests together](../sdd/NPU.md#ip-npu-r7)

Mix 8K and 114K contexts in the same scheduling table and measure the cost of alignment and scheduling.

**RTL Implementation** · partial · No reviewed RTL location

**Verification** · [V-npu-R7](../trace/V-npu-R7.md) · gap · 0/4 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R7)

**PnR** · Physical scope for this IP

- [PNR-model](../trace/PNR-model.md) · separate
