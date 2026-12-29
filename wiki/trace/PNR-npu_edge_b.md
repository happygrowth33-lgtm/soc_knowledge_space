# Tile B weight interface

`PNR-npu_edge_b` · [Guide](../guide.md) · [Design status](../../index.html)

Connect the memories and wires that supply weights to tile B.

Last ASAP7 stage · clock tree · [Open block history](../../index.html#pnr/npu_edge_b)

## 설계 기록 · npu_edge_b

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

memories and wires at the weight edge of tile B

**기록 단계 · clock tree**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| npu_edge_b_asap7_1000_cg | 51,320 | 36 | ≈ 1,047 | set-up -517 ps in 20 paths; 35 slow edges; 2 loads too large |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L83) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

기존 심사 항목이 없다.
