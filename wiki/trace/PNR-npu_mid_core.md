# Logic between compute tiles

`PNR-npu_mid_core` · [Guide](../guide.md) · [Design status](../../index.html)

Connect the two FP4 tiles in the middle of a strip.

Last ASAP7 stage · clock tree · [Open block history](../../index.html#pnr/npu_mid_core)

## 설계 기록 · npu_mid_core

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

middle of the strip, between its two FP4 tiles

**기록 단계 · clock tree**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| npu_mid_core_asap7_1000_cg | 74,023 | 5 | ≈ 951 | set-up -144 ps in 342 paths; 288 slow edges; 1 load too large |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L80) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

기존 심사 항목이 없다.
