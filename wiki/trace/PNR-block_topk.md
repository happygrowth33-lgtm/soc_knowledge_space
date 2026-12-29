# Attention block selection

**Micro Architecture Planning** · [MA-VECTOR · Vector score and block selection](../microarchitecture/MA-VECTOR.md)

`PNR-block_topk` · [Guide](../guide.md) · [Design status](../../index.html)

Select the most relevant blocks for each query token.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/block_topk)

## 설계 기록 · block_topk

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

best blocks of a query token for the attention

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| block_topk_asap7_900_cg_hard | 75,599 |  | 1,186 / 783 | 0 routing violations |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L99) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [npu/R6](IP-npu-R6.md) | 인덱스 검색과 상위 블록 선택 | partial | [gap](V-npu-R6.md) |
