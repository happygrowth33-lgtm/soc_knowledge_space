# Channel DMA recovery

[All plans](index.md) · [MA-DMA in the dashboard](../../index.html#ma/MA-DMA) · Draft · Revision `07a6001cf56b`

## Micro Architecture Planning

**Interface** · HBM, channel DMA and HBF

Split flash reads and page writes into separate contexts. Arbitrate commands, queries and pages on the shared outbound path.

**Control, limits and open checks** · On link loss, account for committed pages before retry or abort. Check both directions with acknowledgements outstanding.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/soc.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-sys-S31

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S31](../trace/IP-sys-S31.md) → **MA-DMA** · primary · SS-FAULT

[sys/S31 · Resolve pending DMA transfers after link loss](../sdd/SYS.md#ip-sys-s31)

Drop the link partway through a transfer and check that firmware can tell which data was committed.

Other plans · [MA-FAULT](MA-FAULT.md) · [MA-HOST](MA-HOST.md)

**RTL Implementation** · partial · [rtl/soc/chan_dma.sv L192](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/chan_dma.sv#L192)

**Verification** · [V-sys-S31](../trace/V-sys-S31.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S31)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate
