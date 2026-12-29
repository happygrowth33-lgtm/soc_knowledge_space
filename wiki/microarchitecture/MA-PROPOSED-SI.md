# Physical lane margins

[All plans](index.md) · [MA-PROPOSED-SI in the dashboard](../../index.html#ma/MA-PROPOSED-SI) · Proposed · Revision `ef5bc22785f5`

## Micro Architecture Planning

**Interface** · x64 bumps, receiver and sideband

Align the two bump maps and specify receiver measurements for clock, data and sideband signals.

**Control, limits and open checks** · Measure the eye and raw error rate at 32 GT/s, including the first and last transfers.

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-UCIE-BER

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-SI](../trace/SS-SI.md) → [IP-UCIE-BER](../trace/IP-UCIE-BER.md) → **MA-PROPOSED-SI** · proposed · SS-SI

[UCIE-BER · Measure the raw link error rate](../sdd/UCIe.md#ip-ucie-ber)

Use the 10⁻¹⁵ limit for the 32 GT/s advanced package. Report bits tested, errors and confidence. Keep negotiated retry active until the next link initialization.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-BER](../trace/V-UCIE-BER.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-BER)

**PnR** · Physical scope for this IP

- [PNR-phy](../trace/PNR-phy.md) · external

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-BUMP

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-SI](../trace/SS-SI.md) → [IP-UCIE-BUMP](../trace/IP-UCIE-BUMP.md) → **MA-PROPOSED-SI** · proposed · SS-SI

[UCIE-BUMP · Match the x64 bump map at both ends](../sdd/UCIe.md#ip-ucie-bump)

Check the package connections for opens, shorts and alignment. Compare the extracted channel loss and crosstalk at 32 GT/s with Table 5-17.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-BUMP](../trace/V-UCIE-BUMP.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-BUMP)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · external

- [PNR-phy](../trace/PNR-phy.md) · external

### IP-UCIE-CLOCK

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-SI](../trace/SS-SI.md) → [IP-UCIE-CLOCK](../trace/IP-UCIE-CLOCK.md) → **MA-PROPOSED-SI** · proposed · SS-SI

[UCIE-CLOCK · Keep the first and last transfers intact](../sdd/UCIe.md#ip-ucie-clock)

Check skew, supply noise and clock gating at the electrical limits. Compare data and valid signals as the link enters and leaves idle.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-CLOCK](../trace/V-UCIE-CLOCK.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-CLOCK)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · external

- [PNR-phy](../trace/PNR-phy.md) · external

### IP-UCIE-SBPHY

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-SI](../trace/SS-SI.md) → [IP-UCIE-SBPHY](../trace/IP-UCIE-SBPHY.md) → **MA-PROPOSED-SI** · proposed · SS-SI

[UCIE-SBPHY · Measure the sideband at the receiver](../sdd/UCIe.md#ip-ucie-sbphy)

At 800 MT/s, check at least 200 ps of setup and hold around the falling edge. Exercise permitted requests while the main clock is stopped.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-SBPHY](../trace/V-UCIE-SBPHY.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-SBPHY)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · external

- [PNR-phy](../trace/PNR-phy.md) · external

### IP-UCIE-TXRX

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-SI](../trace/SS-SI.md) → [IP-UCIE-TXRX](../trace/IP-UCIE-TXRX.md) → **MA-PROPOSED-SI** · proposed · SS-SI

[UCIE-TXRX · Measure signal margin at 32 GT/s](../sdd/UCIe.md#ip-ucie-txrx)

At the specified minimum swing with equalization enabled, test each lane against the 40 mV by 0.65 UI eye mask across operating corners.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-TXRX](../trace/V-UCIE-TXRX.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-TXRX)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · external

- [PNR-phy](../trace/PNR-phy.md) · external
