# HBM4 channel controller

**Micro Architecture Planning** · [MA-MEM · Memory mesh arbitration](../microarchitecture/MA-MEM.md) · [MA-WEIGHT · Expert weight delivery](../microarchitecture/MA-WEIGHT.md)

`PNR-hbm_ctrl_ram` · [Guide](../guide.md) · [Design status](../../index.html)

Connect one HBM4 channel controller to its 96 RAM blocks.

Last ASAP7 stage · clock tree · [Open block history](../../index.html#pnr/hbm_ctrl_ram)

## 설계 기록 · hbm_ctrl_ram

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

HBM4 channel controller with its 96 RAM macros

**기록 단계 · clock tree**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbm_ctrl_ram_asap7_1000_cg | 131,958 | 96 | ≈ 1,064 | 4 slow edges |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L101) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [npu/R2](IP-npu-R2.md) | HBM에 둔 가중치 링 | full | [gap](V-npu-R2.md) |
