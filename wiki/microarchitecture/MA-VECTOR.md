# Vector score and block selection

[All plans](index.md) · [MA-VECTOR in the dashboard](../../index.html#ma/MA-VECTOR) · Draft · Revision `3328d541b4c7`

## Micro Architecture Planning

**Interface** · Score lanes and top-k selector

Accumulate scores per block and maintain a ranked candidate list during one scan.

**Control, limits and open checks** · Sweep stride, head count, dimensions and list size. Check ties and final ordering against the reference.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/vec.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-npu-R6

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-EXEC](../trace/SS-EXEC.md) → [IP-npu-R6](../trace/IP-npu-R6.md) → **MA-VECTOR** · primary · SS-TILES

[npu/R6 · Select the right blocks in a single scan](../sdd/NPU.md#ip-npu-r6)

Sweep the key spacing, dimensions, heads and selection count. Compare each ranked list with the reference.

**RTL Implementation** · partial · [rtl/vec/block_topk.sv L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/vec/block_topk.sv#L76) · [rtl/vec/vec_score16.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/vec/vec_score16.sv#L21)

**Verification** · [V-npu-R6](../trace/V-npu-R6.md) · gap · 0/6 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R6)

**PnR** · Physical scope for this IP

- [PNR-block_topk](../trace/PNR-block_topk.md) · accepted · [Historical accepted · block_topk_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L99)

Design mapping

- `rtl/vec/block_topk.sv` → block_topk (block)
