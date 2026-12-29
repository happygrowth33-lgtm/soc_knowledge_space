# Memory mesh arbitration

[All plans](index.md) · [MA-MEM in the dashboard](../../index.html#ma/MA-MEM) · Draft · Revision `95a0294d0cea`

## Micro Architecture Planning

**Interface** · Tile requests, ring and HBM ports

Track request class and return destination through contention. Reserve enough return bandwidth for a full burst.

**Control, limits and open checks** · For a 4 KiB return compare p99 against 600 attention cycles, 400 matrix cycles and 1,800 under peak ring contention.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbm.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-npu-R10

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R10](../trace/IP-npu-R10.md) → **MA-MEM** · primary · SS-MEM

[npu/R10 · Keep the slowest block reads within budget](../sdd/NPU.md#ip-npu-r10)

For a 4 KiB return, the 99th percentile may take up to 600 cycles for attention, 400 for matrix work and 1,800 at peak ring contention.

**RTL Implementation** · full · [rtl/soc/mem_end.sv L75](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L75) · [rtl/soc/mem_node.sv L134](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_node.sv#L134) · [rtl/soc/mem_port.sv L111](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_port.sv#L111)

**Verification** · [V-npu-R10](../trace/V-npu-R10.md) · gap · 0/3 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R10)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate

### IP-npu-R11

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R11](../trace/IP-npu-R11.md) → **MA-MEM** · primary · SS-MEM

[npu/R11 · Sustain simultaneous HBM reads and writes](../sdd/NPU.md#ip-npu-r11)

In one interval, reach 200 GB/s of reads and 60 GB/s of writes through the 30-stage memory model.

**RTL Implementation** · full · [rtl/soc/mem_end.sv L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L76) · [rtl/soc/mem_end.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L97) · [rtl/soc/mem_port.sv L107](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_port.sv#L107)

**Verification** · [V-npu-R11](../trace/V-npu-R11.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R11)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate

### IP-npu-R2

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R2](../trace/IP-npu-R2.md) → **MA-MEM** · shared · SS-MEM

[npu/R2 · Move HBM weights around the ring](../sdd/NPU.md#ip-npu-r2)

Measure both directions together and verify readback. The controller configuration needs at least 110 GB/s in each direction.

Other plans · [MA-WEIGHT](MA-WEIGHT.md)

**RTL Implementation** · full · [rtl/hbm/hbm_ctrl.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbm/hbm_ctrl.sv#L1) · [rtl/soc/mem_end.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L97) · [rtl/soc/ring_link.sv L53](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ring_link.sv#L53)

**Verification** · [V-npu-R2](../trace/V-npu-R2.md) · gap · 0/4 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R2)

**PnR** · Physical scope for this IP

- [PNR-hbm_ctrl_ram](../trace/PNR-hbm_ctrl_ram.md) · clock tree · [Historical clock tree · hbm_ctrl_ram_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L101)

- [PNR-system](../trace/PNR-system.md) · separate

### IP-npu-R9

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R9](../trace/IP-npu-R9.md) → **MA-MEM** · primary · SS-MEM

[npu/R9 · Share memory bandwidth across tiles](../sdd/NPU.md#ip-npu-r9)

Measure all 32 tiles with and without ring traffic. Check 64 B per cycle and 95% utilization with no ring load.

**RTL Implementation** · full · [rtl/soc/mem_node.sv L149](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_node.sv#L149) · [rtl/soc/mem_port.sv L107](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_port.sv#L107) · [rtl/soc/mesh_router.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mesh_router.sv#L160)

**Verification** · [V-npu-R9](../trace/V-npu-R9.md) · gap · 0/4 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R9)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate

### IP-sys-S36

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S36](../trace/IP-sys-S36.md) → **MA-MEM** · primary · SS-MEM

[sys/S36 · Keep every workload moving under mixed traffic](../sdd/SYS.md#ip-sys-s36)

Run competing workloads for an extended period and measure service latency and starvation.

**RTL Implementation** · partial · [rtl/soc/mem_node.sv L149](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_node.sv#L149) · [rtl/soc/mesh_router.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mesh_router.sv#L160)

**Verification** · [V-sys-S36](../trace/V-sys-S36.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S36)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate
