# Expert weight delivery

[All plans](index.md) · [MA-WEIGHT in the dashboard](../../index.html#ma/MA-WEIGHT) · Draft · Revision `03564e8261db`

## Micro Architecture Planning

**Interface** · HBM ring and expert adapter

Schedule weight bursts into the next available expert buffer while the current tile consumes its input.

**Control, limits and open checks** · Measure sustained feed under ring contention and compare the bytes consumed at each tile with the source.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/engine.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-rate

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-IO](../trace/SS-IO.md) → [IP-hbf-rate](../trace/IP-hbf-rate.md) → **MA-WEIGHT** · shared · SS-WEIGHT

[need/rate · Sustain 3.072 TB/s from one HBF stack](../sdd/HBF.md#ip-hbf-rate)

At speed grade 3, all 16 channels must deliver at least 192 GB/s each. Measure them over the same interval and count each completed byte once.

Other plans · [MA-CHANNEL](MA-CHANNEL.md)

**RTL Implementation** · full · [rtl/hbf/hbf_base_die.sv L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L19) · [rtl/hbf/hbf_rd_core.sv L294](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_core.sv#L294) · [rtl/link/hbf_link_dev.sv L42](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_dev.sv#L42)

**Verification** · [V-hbf-rate](../trace/V-hbf-rate.md) · gap · 0/4 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#need/rate)

**PnR** · Physical scope for this IP

- [PNR-hbf_base_die_ch](../trace/PNR-hbf_base_die_ch.md) · clock tree · [Historical clock tree · hbf_base_die_ch_asap7_1000_STAGES0_t5](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L48) · Repeat the integration test after changes to the read and write paths.

- [PNR-hbf_base_die_fdi](../trace/PNR-hbf_base_die_fdi.md) · accepted · [Historical accepted · hbf_base_die_fdi_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L68)

- [PNR-system](../trace/PNR-system.md) · separate

Design mapping

- `rtl/hbf/hbf_rd_core.sv` → hbf_rd_core (block)
- `rtl/link/hbf_link_dev.sv` → hbf_link_dev (block)

### IP-npu-R1

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-EXEC](../trace/SS-EXEC.md) → [IP-npu-R1](../trace/IP-npu-R1.md) → **MA-WEIGHT** · primary · SS-WEIGHT

[npu/R1 · Feed the expert engines at full speed](../sdd/NPU.md#ip-npu-r1)

With four channels and 32 rows, compare bandwidth before and after the mesh. Each channel should reach 191.5 GB/s for M4 and 191.3 GB/s for V4.1-Flash.

**RTL Implementation** · full · [rtl/engine/expert_engine.sv L146](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/engine/expert_engine.sv#L146) · [rtl/soc/eng_adapter.sv L121](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter.sv#L121)

**Verification** · [V-npu-R1](../trace/V-npu-R1.md) · gap · 0/2 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R1)

**PnR** · Physical scope for this IP

- [PNR-npu_disp](../trace/PNR-npu_disp.md) · accepted · [Historical accepted · npu_disp_asap7_1000_cg_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L81)

- [PNR-pe_group_fp4](../trace/PNR-pe_group_fp4.md) · accepted · [Historical accepted · pe_group_fp4_asap7_1000_v2](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L94)

- [PNR-system](../trace/PNR-system.md) · separate

### IP-npu-R2

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R2](../trace/IP-npu-R2.md) → **MA-WEIGHT** · primary · SS-WEIGHT

[npu/R2 · Move HBM weights around the ring](../sdd/NPU.md#ip-npu-r2)

Measure both directions together and verify readback. The controller configuration needs at least 110 GB/s in each direction.

Other plans · [MA-MEM](MA-MEM.md)

**RTL Implementation** · full · [rtl/hbm/hbm_ctrl.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbm/hbm_ctrl.sv#L1) · [rtl/soc/mem_end.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L97) · [rtl/soc/ring_link.sv L53](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ring_link.sv#L53)

**Verification** · [V-npu-R2](../trace/V-npu-R2.md) · gap · 0/4 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R2)

**PnR** · Physical scope for this IP

- [PNR-hbm_ctrl_ram](../trace/PNR-hbm_ctrl_ram.md) · clock tree · [Historical clock tree · hbm_ctrl_ram_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L101)

- [PNR-system](../trace/PNR-system.md) · separate
