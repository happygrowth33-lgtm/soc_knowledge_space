# Sideband transaction control

[All plans](index.md) · [MA-PROPOSED-SB in the dashboard](../../index.html#ma/MA-PROPOSED-SB) · Proposed · Revision `909afcf68e06`

## Micro Architecture Planning

**Interface** · Sideband parser and credit return

Validate the message and match a reply with its request before updating register state.

**Control, limits and open checks** · Inject malformed messages during credit starvation and require forward progress.

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-UCIE-SBCREDIT

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-SB](../trace/SS-SB.md) → [IP-UCIE-SBCREDIT](../trace/IP-UCIE-SBCREDIT.md) → **MA-PROPOSED-SB** · proposed · SS-SB

[UCIE-SBCREDIT · Keep sideband traffic moving](../sdd/UCIe.md#ip-ucie-sbcredit)

Exhaust credits, stall the partner and resume traffic. Check for missing replies, negative credits and a link that never recovers.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-SBCREDIT](../trace/V-UCIE-SBCREDIT.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-SBCREDIT)

**PnR** · Physical scope for this IP

- [PNR-hbf_sbreg_host](../trace/PNR-hbf_sbreg_host.md) · not_run · [Historical accepted · hbf_sbreg_host_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L75)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-SBMSG

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-SB](../trace/SS-SB.md) → [IP-UCIE-SBMSG](../trace/IP-UCIE-SBMSG.md) → **MA-PROPOSED-SB** · proposed · SS-SB

[UCIE-SBMSG · Reject malformed sideband messages](../sdd/UCIe.md#ip-ucie-sbmsg)

Vary the opcode, length, destination and payload. Invalid packets must leave control registers and link state unchanged.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-SBMSG](../trace/V-UCIE-SBMSG.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-SBMSG)

**PnR** · Physical scope for this IP

- [PNR-hbf_sbreg](../trace/PNR-hbf_sbreg.md) · not_run · [Historical accepted · hbf_sbreg_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L47)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-SBREG

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-SB](../trace/SS-SB.md) → [IP-UCIE-SBREG](../trace/IP-UCIE-SBREG.md) → **MA-PROPOSED-SB** · proposed · SS-SB

[UCIE-SBREG · Match each sideband reply to its request](../sdd/UCIe.md#ip-ucie-sbreg)

Check addresses, access width and response codes. At offset 0x8004, wait for busy to clear before sending another request through 0x8010.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-SBREG](../trace/V-UCIE-SBREG.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-SBREG)

**PnR** · Physical scope for this IP

- [PNR-hbf_sbreg](../trace/PNR-hbf_sbreg.md) · not_run · [Historical accepted · hbf_sbreg_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L47)

- [PNR-hbf_sbreg_host](../trace/PNR-hbf_sbreg_host.md) · not_run · [Historical accepted · hbf_sbreg_host_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L75)

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · not_run · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)
