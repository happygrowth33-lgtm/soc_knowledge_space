# Link compliance plan

[All plans](index.md) · [MA-PROPOSED-COMPLY in the dashboard](../../index.html#ma/MA-PROPOSED-COMPLY) · Proposed · Revision `9e71e7851ce1`

## Micro Architecture Planning

**Interface** · Independent partner and package fixture

Define a supported configuration set and connect the adapter to a separate reference partner.

**Control, limits and open checks** · Require negative negotiation cases and measured package limits before extending compliance claims.

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-UCIE-GOLD

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-COMPLY](../trace/SS-COMPLY.md) → [IP-UCIE-GOLD](../trace/IP-UCIE-GOLD.md) → **MA-PROPOSED-COMPLY** · proposed · SS-COMPLY

[UCIE-GOLD · Test the adapter against an independent partner](../sdd/UCIe.md#ip-ucie-gold)

Run normal, error and recovery traffic in both directions. Separate adapter compliance from the HBF protocol tests above it.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-GOLD](../trace/V-UCIE-GOLD.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-GOLD)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · external

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

### IP-UCIE-PHYTEST

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-COMPLY](../trace/SS-COMPLY.md) → [IP-UCIE-PHYTEST](../trace/IP-UCIE-PHYTEST.md) → **MA-PROPOSED-COMPLY** · proposed · SS-COMPLY

[UCIE-PHYTEST · Run physical compliance tests on the chosen package](../sdd/UCIe.md#ip-ucie-phytest)

Compare injected faults with measured results across speeds and lanes. Exit test mode and verify the first normal transaction.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-PHYTEST](../trace/V-UCIE-PHYTEST.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-PHYTEST)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · external

- [PNR-phy](../trace/PNR-phy.md) · external

### IP-UCIE-SCOPE

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-COMPLY](../trace/SS-COMPLY.md) → [IP-UCIE-SCOPE](../trace/IP-UCIE-SCOPE.md) → **MA-PROPOSED-COMPLY** · proposed · SS-COMPLY

[UCIE-SCOPE · Decline configurations this design does not support](../sdd/UCIe.md#ip-ucie-scope)

Offer only incompatible modes such as x32 or PCIe-only traffic. The HBF link must never advertise a false match or start a transfer.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-SCOPE](../trace/V-UCIE-SCOPE.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-SCOPE)

**PnR** · Physical scope for this IP

- [PNR-optional](../trace/PNR-optional.md) · unallocated

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · not_run · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.
