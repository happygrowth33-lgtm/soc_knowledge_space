# Keep the NPU supplied with data

`SOC-04` · [Guide](../guide.md) · [Design status](../../index.html)

Check that the same hardware and firmware can run the target models and keep up with their memory traffic.

Architecture goal · [ARD-04](ARD-04.md)

| Subsystem | What it must do |
| --- | --- |
| [Expert and attention engines](SS-EXEC.md) | Check model dimensions and deliver the right weights, activations, keys and values to each engine. |
| [Memory traffic](SS-NOC.md) | Check throughput, tail latency and timing when traffic flows in both directions. |
| [NPU firmware](SS-FW.md) | Issue each layer on time, log data errors and compare the results of repeated runs. |

## How to verify this SoC requirement

[soc.md L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L21) · [soc.md L23](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L23) · [soc.md L28](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L28) · [soc.md L29](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L29) · [soc.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L33) · [npu_hbf_design.md L9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md#L9)

Run both models against versioned references. Check layer outputs, issue deadlines and the 99th percentile of memory latency under contention. Replay a step after a recoverable page fault and require a bit-for-bit match with the clean run.

23 requirements across 3 subsystems · 1 blocked · 1 model only · 21 need evidence

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-EXEC · Expert and attention engines](SS-EXEC.md) | [soc.md L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L21) · [soc.md L24](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L24) | [npu/R1](IP-npu-R1.md) | Each channel reaches at least 191.5 GB/s for M4 and 191.3 GB/s for V4.1-Flash in this bench. Every checked output matches the reference. | [Needs evidence](V-npu-R1.md) | [npu_disp](PNR-npu_disp.md) · Block accepted<br>[pe_group_fp4](PNR-pe_group_fp4.md) · Block accepted<br>[system](PNR-system.md) · Separate scope |
| [SS-NOC · Memory traffic](SS-NOC.md) | [soc.md L29](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L29) · [soc.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L30) | [npu/R10](IP-npu-R10.md) | The 99th percentile stays within 600 cycles for attention and 400 for matrix work without ring traffic. Under peak contention it stays within 1,800 cycles. | [Needs evidence](V-npu-R10.md) | [system](PNR-system.md) · Separate scope |
| [SS-FW · NPU firmware](SS-FW.md) | [soc.md L23](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L23) · [soc.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L33) | [npu/R16](IP-npu-R16.md) | Each issue takes at most 150 cycles and CPU utilization stays at or below 50% in the measured interval. No layer is skipped or repeated. | [Needs evidence](V-npu-R16.md) | [software](PNR-software.md) · Separate scope |

Open question · Populate the missing engine settings in the M4 and V4.1 run tables. The two reduced workloads and the R8 chain-model result leave the full workload review open.

## 설계 기록 · NPU 실행과 메모리 시스템

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → SOC-04

모델별 형상·메모리 사용률·지연 조건과 온칩 네트워크 처리량을 충족하고, 재실행 시 데이터와 제어 순서를 보존한다.

대체 블록이나 체인 모델로 얻은 결과의 적용 범위를 명시한다. 전체 칩 부하와 펌웨어를 결합한 시험을 분리한다.

## 하위 검증 기준선

23건 · blocked 1 · gap 21 · pass (모델) 1

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [전문가·어텐션 실행](SS-EXEC.md) | 모델별 형상과 선택 수를 검사하고 가중치·활성값·키와 값을 연산기에 공급한다. | 6 |
| [메모리·인터커넥트](SS-NOC.md) | 동시 접근과 양방향 전송에서 처리량, 꼬리 지연과 타이밍 여유를 확인한다. | 9 |
| [실행 제어·펌웨어](SS-FW.md) | 레이어를 기한 안에 발행하고 데이터 오류를 기록한다. 재실행 결과의 일관성을 확인한다. | 8 |
