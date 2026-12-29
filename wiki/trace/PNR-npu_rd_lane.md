# NPU read lane

**Micro Architecture Planning** · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md)

`PNR-npu_rd_lane` · [Guide](../guide.md) · [Design status](../../index.html)

Buffer up to 256 KiB of page data on one of four read lanes.

Last ASAP7 stage · clock tree · [Open block history](../../index.html#pnr/npu_rd_lane)

## 설계 기록 · npu_rd_lane

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

one of four read lanes with its page buffer of 256 KiB

**기록 단계 · clock tree**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| npu_rd_lane_asap7_1000_cg | 49,150 | 4 | ≈ 916 | set-up -92 ps in 570 paths; 186 slow edges; 1 load too large |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L76) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [npu/R19](IP-npu-R19.md) | 플래시 페이지 유실 기록과 스텝 재실행 | partial | [gap](V-npu-R19.md) |
