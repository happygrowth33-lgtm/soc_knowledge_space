# NPU firmware

`SS-FW` · [Guide](../guide.md) · [Design status](../../index.html)

Issue each layer on time, log data errors and compare the results of repeated runs.

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → SS-FW · [Open this subsystem](../../index.html#arch/SS-FW)

## Sources and test procedure

[soc.md L23](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L23) · [soc.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L33)

**Test setup** · Run both models with one RTL configuration and the same controller binary. Measure the cost of issuing each record at a 2 ns CPU period.

**Pass criterion** · Each issue takes at most 150 cycles and CPU utilization stays at or below 50% in the measured interval. No layer is skipped or repeated.

**Save for review** · Firmware hash, engine table, layer trace, issue latency and CPU busy counters

Example · [npu/R16](IP-npu-R16.md) → [Needs evidence](V-npu-R16.md) → [software](PNR-software.md) · Separate scope

## Baseline review · 8 requirements

1 blocked · 7 need evidence

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [npu/R3](IP-npu-R3.md) | [soc.md L23](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L23) | Use one RTL configuration and firmware build. Compare each model’s output with its reference. | [Blocked](V-npu-R3.md) | [software](PNR-software.md) · Separate scope |
| [npu/R14](IP-npu-R14.md) | [soc.md L32](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L32) | When the next layer record arrives 8.5 µs early, the controller must keep the expert engines running without a gap. | [Needs evidence](V-npu-R14.md) | [software](PNR-software.md) · Separate scope |
| [npu/R16](IP-npu-R16.md) | [soc.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L33) | At a 2 ns clock, each record must take at most 150 cycles to send. CPU utilization must stay at or below 50% over the same interval. | [Needs evidence](V-npu-R16.md) | [software](PNR-software.md) · Separate scope |
| [npu/R21](IP-npu-R21.md) | [soc.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L38) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118) | Measure rewrite rates at full and thermally limited speeds while keeping the expert bandwidth loss at or below 1%. | [Needs evidence](V-npu-R21.md) | [software](PNR-software.md) · Separate scope |
| [npu/R22](IP-npu-R22.md) | [soc.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L38) | Check the 64 B host command format and ensure that logits stay on the chip during normal work, failures and retries. | [Needs evidence](V-npu-R22.md) | [software](PNR-software.md) · Separate scope |
| [npu/R15](IP-npu-R15.md) | [soc.md L32](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L32) | A record arriving 600 cycles early must allow a seamless handoff. Delays must never cause skipped or repeated jobs. | [Needs evidence](V-npu-R15.md) | [attn_tile](PNR-attn_tile.md) · Wires drawn<br>[software](PNR-software.md) · Separate scope |
| [npu/R19](IP-npu-R19.md) | [soc.md L36](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L36) | Log the lost page, recover the data and replay the step. Compare the output bit for bit with the original run. | [Needs evidence](V-npu-R19.md) | [npu_rd_lane](PNR-npu_rd_lane.md) · Clock tree<br>[software](PNR-software.md) · Separate scope |
| [npu/R23](IP-npu-R23.md) | [soc.md L39](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L39) | Read back the latest committed write and compare results while changing delays, phase and stalls independently. | [Needs evidence](V-npu-R23.md) | [system](PNR-system.md) · Separate scope<br>[software](PNR-software.md) · Separate scope |

## 설계 기록 · 실행 제어·펌웨어

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → SS-FW

레이어를 기한 안에 발행하고 데이터 오류를 기록한다. 재실행 결과의 일관성을 확인한다.

8건 · blocked 1 · gap 7

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [npu/R3](IP-npu-R3.md) | 한 회로와 펌웨어로 여러 모델 실행 | partial | [blocked](V-npu-R3.md) | [software · 별도 판정](PNR-software.md) |
| [npu/R14](IP-npu-R14.md) | 전문가 엔진의 제어 대기 방지 | full | [gap](V-npu-R14.md) | [software · 별도 판정](PNR-software.md) |
| [npu/R16](IP-npu-R16.md) | 제어 CPU의 발행 시간과 점유율 | full | [gap](V-npu-R16.md) | [software · 별도 판정](PNR-software.md) |
| [npu/R21](IP-npu-R21.md) | 백그라운드 플래시 관리 | full | [gap](V-npu-R21.md) | [software · 별도 판정](PNR-software.md) |
| [npu/R22](IP-npu-R22.md) | 호스트 명령 크기와 로짓 보존 | partial | [gap](V-npu-R22.md) | [software · 별도 판정](PNR-software.md) |
| [npu/R15](IP-npu-R15.md) | 어텐션 타일의 제어 대기 방지 | partial | [gap](V-npu-R15.md) | [attn_tile · wires drawn](PNR-attn_tile.md) / [software · 별도 판정](PNR-software.md) |
| [npu/R19](IP-npu-R19.md) | 플래시 페이지 유실 기록과 스텝 재실행 | partial | [gap](V-npu-R19.md) | [npu_rd_lane · clock tree](PNR-npu_rd_lane.md) / [software · 별도 판정](PNR-software.md) |
| [npu/R23](IP-npu-R23.md) | 쓰기 완료 뒤 읽기와 반복 결정성 | partial | [gap](V-npu-R23.md) | [system · 별도 판정](PNR-system.md) / [software · 별도 판정](PNR-software.md) |
