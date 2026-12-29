# Attention control

**Micro Architecture Planning** · [MA-ATTN · Attention tile and KV buffering](../microarchitecture/MA-ATTN.md)

`PNR-attn_head` · [Guide](../guide.md) · [Design status](../../index.html)

Sequence the tile, buffer keys and values and manage division.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/attn_head)

## 설계 기록 · attn_head

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

sequencer, key/value buffer, dividers of the tile

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| attn_head_asap7_1000_cg | 79,004 | 67 | 1,041 / 700 | 0 routing violations |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L110) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [npu/R5](IP-npu-R5.md) | 어텐션의 키·값·헤드·블록 형상 | partial | [gap](V-npu-R5.md) |
