# Layer dispatch

**Micro Architecture Planning** · [MA-EXPERT · Expert compute tile](../microarchitecture/MA-EXPERT.md) · [MA-WEIGHT · Expert weight delivery](../microarchitecture/MA-WEIGHT.md)

`PNR-npu_disp` · [Guide](../guide.md) · [Design status](../../index.html)

Dispatch work and maintain the layer lists for a stack.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/npu_disp)

## 설계 기록 · npu_disp

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

dispatcher and the lists of the layers, one per stack

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| npu_disp_asap7_1000_cg_e1 | 27,891 | 7 | 1,139 / 779 | 0 routing violations |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L81) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [npu/R1](IP-npu-R1.md) | 전문가 가중치 공급 대역폭 | full | [gap](V-npu-R1.md) |
| [npu/R4](IP-npu-R4.md) | 전문가 형상·선택 수·활성값 폭 | partial | [gap](V-npu-R4.md) |
