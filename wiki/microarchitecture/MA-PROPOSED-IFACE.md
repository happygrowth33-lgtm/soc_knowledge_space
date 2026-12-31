# UCIe boundary handshakes

[All plans](index.md) · [MA-PROPOSED-IFACE in the dashboard](../../index.html#ma/MA-PROPOSED-IFACE) · Proposed · Revision `d8f17db410c6`

## Micro Architecture Planning

**Interface** · FDI and RDI

Gate transfer on the corresponding endpoint being ready. Drop a cancelled flit before exposing AXI data.

**Control, limits and open checks** · Exercise pause, resume and cancellation on the last beat.

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-UCIE-CANCEL

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-IFACE](../trace/SS-IFACE.md) → [IP-UCIE-CANCEL](../trace/IP-UCIE-CANCEL.md) → **MA-PROPOSED-IFACE** · proposed · SS-IFACE

[UCIE-CANCEL · Cancel a damaged flit before AXI sees it](../sdd/UCIe.md#ip-ucie-cancel)

Corrupt either half while the receiver is stalled. Check that the cancelled copy is discarded and the corrected replay completes exactly once.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-CANCEL](../trace/V-UCIE-CANCEL.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · review](../../sdd.html#UCIE-CANCEL)

**KV260** · K26-EVTBND · [Component · physical log](../../runs/2026-12-31-evtbnd/fpga/board.log) · All 145 cancel assertions matched the reference at the RX boundary. Still open · Confirm cancelled data never reaches AXI or application state. · [Timing](../../runs/2026-12-31-evtbnd/fpga/timing.rpt)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · not_run · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-FDI

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-IFACE](../trace/SS-IFACE.md) → [IP-UCIE-FDI](../trace/IP-UCIE-FDI.md) → **MA-PROPOSED-IFACE** · proposed · SS-IFACE

[UCIE-FDI · Wait for the protocol receiver to be ready](../sdd/UCIe.md#ip-ucie-fdi)

Delay the receiver handshake during startup. Demonstrate that the first flit reaches the protocol layer once and only after it can accept data.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-FDI](../trace/V-UCIE-FDI.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-FDI)

**PnR** · Physical scope for this IP

- [PNR-hbf_base_die_fdi](../trace/PNR-hbf_base_die_fdi.md) · not_run · [Historical accepted · hbf_base_die_fdi_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L68)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-RDI

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-IFACE](../trace/SS-IFACE.md) → [IP-UCIE-RDI](../trace/IP-UCIE-RDI.md) → **MA-PROPOSED-IFACE** · proposed · SS-IFACE

[UCIE-RDI · Start transfers only when the PHY is ready](../sdd/UCIe.md#ip-ucie-rdi)

Vary reset timing, wake requests and clock acknowledgements. Count one transfer at each valid RDI handshake.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-RDI](../trace/V-UCIE-RDI.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-RDI)

**PnR** · Physical scope for this IP

- [PNR-phy](../trace/PNR-phy.md) · external

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-STALL

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-IFACE](../trace/SS-IFACE.md) → [IP-UCIE-STALL](../trace/IP-UCIE-STALL.md) → **MA-PROPOSED-IFACE** · proposed · SS-IFACE

[UCIE-STALL · Pause transfers at a clean boundary](../sdd/UCIe.md#ip-ucie-stall)

Check the stall handshake on FDI and RDI for each transition. Keep valid and ready-to-send signals low while the upper layer acknowledges the stall.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-STALL](../trace/V-UCIE-STALL.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-STALL)

**PnR** · Physical scope for this IP

- [PNR-hbf_base_die_fdi](../trace/PNR-hbf_base_die_fdi.md) · not_run · [Historical accepted · hbf_base_die_fdi_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L68)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.
