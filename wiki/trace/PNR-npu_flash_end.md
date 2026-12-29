# Flash interface on the NPU

`PNR-npu_flash_end` · [Guide](../guide.md) · [Design status](../../index.html)

Connect the adapter, link, registers and read lanes.

Last ASAP7 stage · clock tree · [Open block history](../../index.html#pnr/npu_flash_end)

## 설계 기록 · npu_flash_end

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

flash end: adapter, link, registers, read lanes

**기록 단계 · clock tree**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| npu_flash_end_asap7_1000_cg | 39,718 | 6 | ≈ 1,231 | set-up -421 ps in 4,236 paths |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L77) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

기존 심사 항목이 없다.
