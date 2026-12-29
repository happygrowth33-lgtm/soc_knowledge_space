# Tile issue schedule

[All plans](index.md) · [MA-ISSUE in the dashboard](../../index.html#ma/MA-ISSUE) · Draft · Revision `4d92f29c51bb`

## Micro Architecture Planning

**Interface** · RISC-V control and job records

Prepare the next tile record while the current operation consumes its buffers. Track availability before issue.

**Control, limits and open checks** · Check expert handoff with 8.5 µs of lead time. Measure attention bubbles and controller issue cycles separately.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/soc.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-npu-R14

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R14](../trace/IP-npu-R14.md) → **MA-ISSUE** · primary · SS-ISSUE

[npu/R14 · Avoid idle cycles between expert layers](../sdd/NPU.md#ip-npu-r14)

When the next layer record arrives 8.5 µs early, the controller must keep the expert engines running without a gap.

**RTL Implementation** · full · [rtl/soc/eng_adapter_rec.sv L119](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter_rec.sv#L119) · [rtl/soc/eng_adapter_rec.sv L153](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter_rec.sv#L153)

**Verification** · [V-npu-R14](../trace/V-npu-R14.md) · gap · 0/2 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R14)

**PnR** · Physical scope for this IP

- [PNR-software](../trace/PNR-software.md) · separate

### IP-npu-R15

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R15](../trace/IP-npu-R15.md) → **MA-ISSUE** · primary · SS-ISSUE

[npu/R15 · Keep attention tiles busy between jobs](../sdd/NPU.md#ip-npu-r15)

A record arriving 600 cycles early must allow a seamless handoff. Delays must never cause skipped or repeated jobs.

**RTL Implementation** · partial · [rtl/attn/attn_tile.sv L20](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/attn/attn_tile.sv#L20)

**Verification** · [V-npu-R15](../trace/V-npu-R15.md) · gap · 0/2 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R15)

**PnR** · Physical scope for this IP

- [PNR-attn_tile](../trace/PNR-attn_tile.md) · wires drawn · [Historical wires drawn · attn_tile_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L114)

- [PNR-software](../trace/PNR-software.md) · separate

Design mapping

- `rtl/attn/attn_tile.sv` → attn_tile (block)

### IP-npu-R16

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R16](../trace/IP-npu-R16.md) → **MA-ISSUE** · primary · SS-ISSUE

[npu/R16 · Give the control CPU enough time to issue work](../sdd/NPU.md#ip-npu-r16)

At a 2 ns clock, each record must take at most 150 cycles to send. CPU utilization must stay at or below 50% over the same interval.

**RTL Implementation** · full · [rtl/soc/ctl_tile.sv L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ctl_tile.sv#L92)

**Verification** · [V-npu-R16](../trace/V-npu-R16.md) · gap · 0/2 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R16)

**PnR** · Physical scope for this IP

- [PNR-software](../trace/PNR-software.md) · separate

### IP-sys-S32

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S32](../trace/IP-sys-S32.md) → **MA-ISSUE** · shared · SS-ISSUE

[sys/S32 · Keep late responses away from reused IDs](../sdd/SYS.md#ip-sys-s32)

Delay an old response until its ID is reused. The new transaction must never receive that response.

Other plans · [MA-ID](MA-ID.md)

**RTL Implementation** · partial · [rtl/soc/ctl_tile.sv L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ctl_tile.sv#L92) · [rtl/soc/mesh_router.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mesh_router.sv#L160)

**Verification** · [V-sys-S32](../trace/V-sys-S32.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S32)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate
