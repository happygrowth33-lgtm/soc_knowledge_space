# FP4 compute tile

`PNR-mac_tile_fp4_core` · [Guide](../guide.md) · [Design status](../../index.html)

Combine four lanes with 32 rows each.

Last ASAP7 stage · clock tree · [Open block history](../../index.html#pnr/mac_tile_fp4_core)

## 설계 기록 · mac_tile_fp4_core

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

tile: four lanes of 32 rows

**기록 단계 · clock tree**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| mac_tile_fp4_core_asap7_1000_ROWS32XA_W12 | 55,315 | 4 | ≈ 1,109 | set-up -360 ps in 1,511 paths |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L95) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

기존 심사 항목이 없다.
