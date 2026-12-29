# Link discovery and management

[All plans](index.md) · [MA-PROPOSED-LINKFW in the dashboard](../../index.html#ma/MA-PROPOSED-LINKFW) · Proposed · Revision `3ff160109f8b`

## Micro Architecture Planning

**Interface** · Management registers and firmware

Discover capabilities before issuing commands. Snapshot interrupt cause before clearing it and distinguish throttle from shutdown.

**Control, limits and open checks** · Define absent optional controls and safe fallback when enumeration fails.

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-UCIE-CSR

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-LINKFW](../trace/SS-LINKFW.md) → [IP-UCIE-CSR](../trace/IP-UCIE-CSR.md) → **MA-PROPOSED-LINKFW** · proposed · SS-LINKFW

[UCIE-CSR · Read link status before issuing a command](../sdd/UCIe.md#ip-ucie-csr)

Check the channel connection at 0x8000. At 0x8004 distinguish ready, down, error, busy and the last response before using the data.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-CSR](../trace/V-UCIE-CSR.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-CSR)

**PnR** · Physical scope for this IP

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · not_run · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

- [PNR-software](../trace/PNR-software.md) · not_applicable

### IP-UCIE-DISC

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-LINKFW](../trace/SS-LINKFW.md) → [IP-UCIE-DISC](../trace/IP-UCIE-DISC.md) → **MA-PROPOSED-LINKFW** · proposed · SS-LINKFW

[UCIE-DISC · Find out what the link actually supports](../sdd/UCIe.md#ip-ucie-disc)

Compare the reported link capability with the format both ends selected. Confirm how firmware reaches the standard registers from the local address map.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-DISC](../trace/V-UCIE-DISC.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-DISC)

**PnR** · Physical scope for this IP

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · not_run · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

- [PNR-software](../trace/PNR-software.md) · not_applicable

### IP-UCIE-ENUM

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-LINKFW](../trace/SS-LINKFW.md) → [IP-UCIE-ENUM](../trace/IP-UCIE-ENUM.md) → **MA-PROPOSED-LINKFW** · proposed · SS-LINKFW

[UCIE-ENUM · Discover optional PCIe control paths safely](../sdd/UCIe.md#ip-ucie-enum)

Check the register locations and interrupts for the chosen enumeration scheme. Firmware must never write through a missing capability.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-ENUM](../trace/V-UCIE-ENUM.md) · conditional · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-ENUM)

**PnR** · Physical scope for this IP

- [PNR-optional](../trace/PNR-optional.md) · unallocated

- [PNR-software](../trace/PNR-software.md) · not_applicable

### IP-UCIE-LOG

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-LINKFW](../trace/SS-LINKFW.md) → [IP-UCIE-LOG](../trace/IP-UCIE-LOG.md) → **MA-PROPOSED-LINKFW** · proposed · SS-LINKFW

[UCIE-LOG · Save the cause before clearing an interrupt](../sdd/UCIe.md#ip-ucie-log)

Capture the channel, timestamp, header and PHY error details. Check simultaneous interrupts, masked events and counter rollover.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-LOG](../trace/V-UCIE-LOG.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-LOG)

**PnR** · Physical scope for this IP

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · not_run · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

- [PNR-software](../trace/PNR-software.md) · not_applicable

### IP-UCIE-MGMT

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-LINKFW](../trace/SS-LINKFW.md) → [IP-UCIE-MGMT](../trace/IP-UCIE-MGMT.md) → **MA-PROPOSED-LINKFW** · proposed · SS-LINKFW

[UCIE-MGMT · Advertise only the management features in use](../sdd/UCIe.md#ip-ucie-mgmt)

Check which management, debug and early download paths are present. Unsupported requests must leave the link and device state unchanged.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-MGMT](../trace/V-UCIE-MGMT.md) · conditional · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-MGMT)

**PnR** · Physical scope for this IP

- [PNR-optional](../trace/PNR-optional.md) · unallocated

- [PNR-software](../trace/PNR-software.md) · not_applicable

### IP-UCIE-POWER

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-LINKFW](../trace/SS-LINKFW.md) → [IP-UCIE-POWER](../trace/IP-UCIE-POWER.md) → **MA-PROPOSED-LINKFW** · proposed · SS-LINKFW

[UCIE-POWER · Distinguish throttling from emergency shutdown](../sdd/UCIe.md#ip-ucie-power)

If enabled, trigger each response and check how firmware records, limits and restores traffic during a thermal event.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-POWER](../trace/V-UCIE-POWER.md) · conditional · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-POWER)

**PnR** · Physical scope for this IP

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · not_run · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

- [PNR-optional](../trace/PNR-optional.md) · unallocated
