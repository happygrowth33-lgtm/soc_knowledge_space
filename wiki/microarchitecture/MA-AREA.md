# Floorplan envelopes

[All plans](index.md) · [MA-AREA in the dashboard](../../index.html#ma/MA-AREA) · Draft · Revision `a83317fca2d9`

## Micro Architecture Planning

**Interface** · Base die, compute dies and bumps

Partition module edges, memory sites and routing corridors before allocating spare area.

**Control, limits and open checks** · Check the 16 × 10.975 mm base outline separately from the 33 × 26 mm compute die. Review the 60% routing limit.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/layout.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-outline

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-hbf-outline](../trace/IP-hbf-outline.md) → **MA-AREA** · primary · SS-AREA

[need/outline · Fit the base die and link modules in the package](../sdd/HBF.md#ip-hbf-outline)

Compare the 16 × 10.975 mm outline and four groups of four UCIe modules with the final placement and bump coordinates.

**RTL Implementation** · partial · No reviewed RTL location

**Verification** · [V-hbf-outline](../trace/V-hbf-outline.md) · gap · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#need/outline)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-npu-R20

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R20](../trace/IP-npu-R20.md) → **MA-AREA** · primary · SS-AREA

[npu/R20 · Stay inside the die area and routing budgets](../sdd/NPU.md#ip-npu-r20)

On each 33 × 26 mm die, allow up to 60 mm² for added cells and RAM. Check each route against the 60% track-use limit.

**RTL Implementation** · partial · No reviewed RTL location

**Verification** · [V-npu-R20](../trace/V-npu-R20.md) · gap · 0/4 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R20)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate
