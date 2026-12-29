# HBF stream startup

[All plans](index.md) · [MA-PROPOSED-STREAM in the dashboard](../../index.html#ma/MA-PROPOSED-STREAM) · Proposed · Revision `2f7845d2146c`

## Micro Architecture Planning

**Interface** · Streaming Format 6 and AXI mapping

Exchange profile synchronization before releasing AXI work. Keep byte placement, credits and IDs local to the selected link.

**Control, limits and open checks** · Check conflicting advertisements and error messages on adjacent links.

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-UCIE-AOU

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-STREAM](../trace/SS-STREAM.md) → [IP-UCIE-AOU](../trace/IP-UCIE-AOU.md) → **MA-PROPOSED-STREAM** · proposed · SS-STREAM

[UCIE-AOU · Start the HBF profile with a Sync message](../sdd/UCIe.md#ip-ucie-aou)

Check profile ID 1, revision 0 and options 0 before exchanging Sync. The current link selects Basic Profile 0, so an independent HBF exchange is still pending.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-AOU](../trace/V-UCIE-AOU.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-AOU)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · not_run · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · not_run · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-AOUERR

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-STREAM](../trace/SS-STREAM.md) → [IP-UCIE-AOUERR](../trace/IP-UCIE-AOUERR.md) → **MA-PROPOSED-STREAM** · proposed · SS-STREAM

[UCIE-AOUERR · Agree on the HBF error message](../sdd/UCIe.md#ip-ucie-aouerr)

Confirm the encoding with the other endpoint before assigning a reserved code. Each failed transaction must close exactly once.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-AOUERR](../trace/V-UCIE-AOUERR.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-AOUERR)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · not_run · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-missing](../trace/PNR-missing.md) · unallocated

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · not_run · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

### IP-UCIE-AXI

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-STREAM](../trace/SS-STREAM.md) → [IP-UCIE-AXI](../trace/IP-UCIE-AXI.md) → **MA-PROPOSED-STREAM** · proposed · SS-STREAM

[UCIE-AXI · Preserve AXI identifiers and credits](../sdd/UCIe.md#ip-ucie-axi)

Exercise the 8 SYNC bits, 9 USER bits and 14 ID bits where the HBF profile uses them. Check for lost data, duplicate responses and credit overruns.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-AXI](../trace/V-UCIE-AXI.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-AXI)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · not_run · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · not_run · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-FORMAT

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-STREAM](../trace/SS-STREAM.md) → [IP-UCIE-FORMAT](../trace/IP-UCIE-FORMAT.md) → **MA-PROPOSED-STREAM** · proposed · SS-STREAM

[UCIE-FORMAT · Keep every byte in its assigned position](../sdd/UCIe.md#ip-ucie-format)

Check all 256 byte positions in both directions. Two header bytes and four CRC bytes leave 250 bytes for the protocol, including its own control information.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-FORMAT](../trace/V-UCIE-FORMAT.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-FORMAT)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · not_run · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · not_run · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-GATE

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-STREAM](../trace/SS-STREAM.md) → [IP-UCIE-GATE](../trace/IP-UCIE-GATE.md) → **MA-PROPOSED-STREAM** · proposed · SS-STREAM

[UCIE-GATE · Hold the first request until the link is ready](../sdd/UCIe.md#ip-ucie-gate)

Delay each startup stage in turn. Check for early acceptance, missing responses and duplicate completions at the first transfer.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-GATE](../trace/V-UCIE-GATE.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · review](../../sdd.html#UCIE-GATE)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · not_run · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · not_run · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-NEG

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-STREAM](../trace/SS-STREAM.md) → [IP-UCIE-NEG](../trace/IP-UCIE-NEG.md) → **MA-PROPOSED-STREAM** · proposed · SS-STREAM

[UCIE-NEG · Agree on Streaming Format 6](../sdd/UCIe.md#ip-ucie-neg)

Both partners must select the same 256-byte format with optional bytes. Do not start traffic when the partners cannot agree.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-NEG](../trace/V-UCIE-NEG.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-NEG)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · not_run · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · not_run · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-TOP

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-STREAM](../trace/SS-STREAM.md) → [IP-UCIE-TOP](../trace/IP-UCIE-TOP.md) → **MA-PROPOSED-STREAM** · proposed · SS-STREAM

[UCIE-TOP · Keep one link independent of the next](../sdd/UCIe.md#ip-ucie-top)

Assign one x64 module and one FDI/RDI pair to each HBF channel. Reset any one of the 16 channels and check the other 15 keep working.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-TOP](../trace/V-UCIE-TOP.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-TOP)

**PnR** · Physical scope for this IP

- [PNR-hbf_base_die_fdi](../trace/PNR-hbf_base_die_fdi.md) · not_run · [Historical accepted · hbf_base_die_fdi_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L68)

- [PNR-system](../trace/PNR-system.md) · external
