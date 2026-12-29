# Host work and maintenance

[All plans](index.md) · [MA-HOST in the dashboard](../../index.html#ma/MA-HOST) · Draft · Revision `7bc2863f3825`

## Micro Architecture Planning

**Interface** · Mailbox, channel DMA and model buffers

Keep model output buffers local. Schedule maintenance copies without reusing a live inference buffer.

**Control, limits and open checks** · Measure foreground progress and verify buffer ownership across cancellation and background work.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/soc.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-npu-R21

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R21](../trace/IP-npu-R21.md) → **MA-HOST** · primary · SS-HOST

[npu/R21 · Run flash maintenance in the background](../sdd/NPU.md#ip-npu-r21)

Measure rewrite rates at full and thermally limited speeds while keeping the expert bandwidth loss at or below 1%.

Other plans · [MA-WEAR](MA-WEAR.md)

**RTL Implementation** · full · [rtl/soc/chan_dma.sv L192](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/chan_dma.sv#L192)

**Verification** · [V-npu-R21](../trace/V-npu-R21.md) · gap · 0/5 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R21)

**PnR** · Physical scope for this IP

- [PNR-software](../trace/PNR-software.md) · separate

### IP-npu-R22

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R22](../trace/IP-npu-R22.md) → **MA-HOST** · primary · SS-HOST

[npu/R22 · Keep model outputs on the chip](../sdd/NPU.md#ip-npu-r22)

Check the 64 B host command format and ensure that logits stay on the chip during normal work, failures and retries.

Other plans · [MA-CONFIG](MA-CONFIG.md)

**RTL Implementation** · partial · No reviewed RTL location

**Verification** · [V-npu-R22](../trace/V-npu-R22.md) · gap · 0/2 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R22)

**PnR** · Physical scope for this IP

- [PNR-software](../trace/PNR-software.md) · separate

### IP-sys-S31

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S31](../trace/IP-sys-S31.md) → **MA-HOST** · shared · SS-HOST

[sys/S31 · Resolve pending DMA transfers after link loss](../sdd/SYS.md#ip-sys-s31)

Drop the link partway through a transfer and check that firmware can tell which data was committed.

Other plans · [MA-DMA](MA-DMA.md) · [MA-FAULT](MA-FAULT.md)

**RTL Implementation** · partial · [rtl/soc/chan_dma.sv L192](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/chan_dma.sv#L192)

**Verification** · [V-sys-S31](../trace/V-sys-S31.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S31)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate
