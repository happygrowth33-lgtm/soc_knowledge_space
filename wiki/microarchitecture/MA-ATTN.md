# Attention tile and KV buffering

[All plans](index.md) · [MA-ATTN in the dashboard](../../index.html#ma/MA-ATTN) · Draft · Revision `4228b19f3e59`

## Micro Architecture Planning

**Interface** · KV buffer and attention datapath

Map heads and blocks to KV storage and feed the selected keys and values into the attention calculation.

**Control, limits and open checks** · Exercise minimum and maximum shapes, partial blocks and simultaneous head requests against the reference.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/attn.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-npu-R5

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-EXEC](../trace/SS-EXEC.md) → [IP-npu-R5](../trace/IP-npu-R5.md) → **MA-ATTN** · primary · SS-TILES

[npu/R5 · Handle different attention shapes](../sdd/NPU.md#ip-npu-r5)

Compare keys, values, head counts and block sizes at their limits against the reference attention calculation.

**RTL Implementation** · partial · [rtl/attn/attn_kvbuf.sv L59](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/attn/attn_kvbuf.sv#L59) · [rtl/attn/attn_tile.sv L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/attn/attn_tile.sv#L129)

**Verification** · [V-npu-R5](../trace/V-npu-R5.md) · gap · 0/7 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R5)

**PnR** · Physical scope for this IP

- [PNR-attn_head](../trace/PNR-attn_head.md) · accepted · [Historical accepted · attn_head_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L110)

- [PNR-attn_tile](../trace/PNR-attn_tile.md) · wires drawn · [Historical wires drawn · attn_tile_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L114)

Design mapping

- `rtl/attn/attn_tile.sv` → attn_tile (block)
