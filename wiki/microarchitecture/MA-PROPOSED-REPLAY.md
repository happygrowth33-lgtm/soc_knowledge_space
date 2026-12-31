# Flit replay design review

[All plans](index.md) · [MA-PROPOSED-REPLAY in the dashboard](../../index.html#ma/MA-PROPOSED-REPLAY) · Proposed · Revision `092ed0d1c455`

## Micro Architecture Planning

**Interface** · Retry window and sequence state

Check each half of the flit and track acknowledged sequence numbers independently of the type field.

**Control, limits and open checks** · Exercise rollover, loss, duplication, parity and retraining with outstanding work. Require agreement on optional modes.

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-UCIE-CRC

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-CRC](../trace/IP-UCIE-CRC.md) → **MA-PROPOSED-REPLAY** · proposed · SS-REPLAY

[UCIE-CRC · Check both halves of each flit](../sdd/UCIe.md#ip-ucie-crc)

Compare both CRCs with the reference circuit using 1,008 single-bit inputs, all zeros and a byte ramp. A bad half must never reach the host as valid data.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-CRC](../trace/V-UCIE-CRC.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · review](../../sdd.html#UCIE-CRC)

**KV260** · K26-EVTBND · [Component · physical log](../../runs/2026-12-31-evtbnd/fpga/board.log) · RX replay matched 64 CRC or framing events across 512 cycles. Still open · Check the independent padding oracle and each CRC bit. · [Timing](../../runs/2026-12-31-evtbnd/fpga/timing.rpt)

**KV260** · K26-RETRY · [Component · physical log](../../runs/2026-12-29-retry/fpga/board.log) · Exercised the CRC function on 1,008 basis vectors plus all-zero and ramp patterns. Still open · Validate both receiver halves and reject faulty traffic against an independent implementation. · [Timing](../../runs/2026-12-29-retry/fpga/timing.rpt)

**PnR** · Physical scope for this IP

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-HDR

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-HDR](../trace/IP-UCIE-HDR.md) → **MA-PROPOSED-REPLAY** · proposed · SS-REPLAY

[UCIE-HDR · Keep acknowledgements out of the flit type](../sdd/UCIe.md#ip-ucie-hdr)

Test all 255 sequence values with each of three header settings. Updating bits 13 and 12 must leave the flit type unchanged.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-HDR](../trace/V-UCIE-HDR.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · review](../../sdd.html#UCIE-HDR)

**KV260** · K26-EVTBND · [Component · physical log](../../runs/2026-12-31-evtbnd/fpga/board.log) · The receiver matched the reference on 45 ACK-valid cycles, including the response number and kind. Still open · Cover reserved encodings, PID fields and exhaustive header mutations. · [Timing](../../runs/2026-12-31-evtbnd/fpga/timing.rpt)

**PnR** · Physical scope for this IP

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-LOSS

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-LOSS](../trace/IP-UCIE-LOSS.md) → **MA-PROPOSED-REPLAY** · proposed · SS-REPLAY

[UCIE-LOSS · Catch a missing or duplicated flit](../sdd/UCIe.md#ip-ucie-loss)

Drop or duplicate a complete flit without a PHY warning. The earlier test delivered incorrect data in all 20 trials of each fault. Define how both ends detect and report it.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-LOSS](../trace/V-UCIE-LOSS.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-LOSS)

**PnR** · Physical scope for this IP

- [PNR-phy](../trace/PNR-phy.md) · external

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-PARITY

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-PARITY](../trace/IP-UCIE-PARITY.md) → **MA-PROPOSED-REPLAY** · proposed · SS-REPLAY

[UCIE-PARITY · Check optional parity testing under load](../sdd/UCIe.md#ip-ucie-parity)

Enable and disable the test, inject a fault and try an unsupported partner. Compare counters and make sure normal traffic stays intact.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-PARITY](../trace/V-UCIE-PARITY.md) · conditional · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-PARITY)

**PnR** · Physical scope for this IP

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-PM

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-PM](../trace/IP-UCIE-PM.md) → **MA-PROPOSED-REPLAY** · proposed · SS-REPLAY

[UCIE-PM · Handle requests to save power](../sdd/UCIe.md#ip-ucie-pm)

The current adapter declines L1 and L2. Verify that the partner receives the refusal and outstanding traffic can continue.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-PM](../trace/V-UCIE-PM.md) · conditional · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-PM)

**PnR** · Physical scope for this IP

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-REPLAY

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-REPLAY](../trace/IP-UCIE-REPLAY.md) → **MA-PROPOSED-REPLAY** · proposed · SS-REPLAY

[UCIE-REPLAY · Replay each flit once, even at rollover](../sdd/UCIe.md#ip-ucie-replay)

Exercise 254 → 255 → 1, late acknowledgements and a full retry buffer. The sender must keep every unacknowledged flit until it is safe to reuse its slot.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-REPLAY](../trace/V-UCIE-REPLAY.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-REPLAY)

**PnR** · Physical scope for this IP

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-STATE

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-STATE](../trace/IP-UCIE-STATE.md) → **MA-PROPOSED-REPLAY** · proposed · SS-REPLAY

[UCIE-STATE · Keep outstanding requests safe during retraining](../sdd/UCIe.md#ip-ucie-state)

Force retraining from either end during traffic. Complete each request once or report its failure. Reject stale responses after a new session starts.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-STATE](../trace/V-UCIE-STATE.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-STATE)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · not_run · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-VENDOR

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-VENDOR](../trace/IP-UCIE-VENDOR.md) → **MA-PROPOSED-REPLAY** · proposed · SS-REPLAY

[UCIE-VENDOR · Use the private retry extension only by agreement](../sdd/UCIe.md#ip-ucie-vendor)

Test new, old and standard partners. Clear the private mode on restart and use it only when both ends support the same version.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-VENDOR](../trace/V-UCIE-VENDOR.md) · conditional · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-VENDOR)

**PnR** · Physical scope for this IP

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.
