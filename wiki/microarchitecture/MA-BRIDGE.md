# Compute die bridge

[All plans](index.md) · [MA-BRIDGE in the dashboard](../../index.html#ma/MA-BRIDGE) · Draft · Revision `d33cdd3d83f8`

## Micro Architecture Planning

**Interface** · Remote activation and reduction ports

Keep direction and destination with each activation or partial sum. Return backpressure to the originating tile.

**Control, limits and open checks** · Stall each direction independently and check ordering and delivery deadlines at both ends.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/soc.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-npu-R12

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R12](../trace/IP-npu-R12.md) → **MA-BRIDGE** · primary · SS-BRIDGE

[npu/R12 · Transfer data both ways between compute dies](../sdd/NPU.md#ip-npu-r12)

Measure both directions together. Each direction needs 230 GB/s for 256 B words and 180 GB/s for 64 B packets.

**RTL Implementation** · full · [rtl/soc/bridge.sv L94](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/bridge.sv#L94) · [rtl/soc/bridge_memory.sv L40](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/bridge_memory.sv#L40) · [rtl/soc/bridge_small.sv L39](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/bridge_small.sv#L39)

**Verification** · [V-npu-R12](../trace/V-npu-R12.md) · gap · 0/2 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R12)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate

### IP-npu-R13

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R13](../trace/IP-npu-R13.md) → **MA-BRIDGE** · primary · SS-BRIDGE

[npu/R13 · Deliver activations and partial sums on time](../sdd/NPU.md#ip-npu-r13)

Check one 64 B packet per line per cycle, 128 activations per engine per cycle and 28 GB/s per stack to both dies.

**RTL Implementation** · full · [rtl/soc/eng_adapter.sv L121](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter.sv#L121) · [rtl/soc/eng_adapter_sum.sv L55](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter_sum.sv#L55) · [rtl/soc/mesh_router.sv L178](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mesh_router.sv#L178)

**Verification** · [V-npu-R13](../trace/V-npu-R13.md) · gap · 0/4 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R13)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate

### IP-npu-R17

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R17](../trace/IP-npu-R17.md) → **MA-BRIDGE** · shared · SS-BRIDGE

[npu/R17 · Allow for clock skew between tiles](../sdd/NPU.md#ip-npu-r17)

Transfer data without errors across phase shifts of 1,152 to 1,760 ps. Check that the test can detect a violation outside the range.

Other plans · [MA-STA](MA-STA.md)

**RTL Implementation** · full · [rtl/soc/gray_port.sv L83](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/gray_port.sv#L83) · [rtl/soc/ss_port.sv L123](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ss_port.sv#L123)

**Verification** · [V-npu-R17](../trace/V-npu-R17.md) · gap · 0/3 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R17)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate
