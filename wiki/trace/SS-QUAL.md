# Product qualification

`SS-QUAL` · [Guide](../guide.md) · [Design status](../../index.html)

Check manufacturing records and isolate delayed responses and partial failures.

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → SS-QUAL · [Open this subsystem](../../index.html#arch/SS-QUAL)

## Sources and test procedure

[soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265) · [hbf_die.md L12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L12)

**Test setup** · Remove one stack during DMA, delay a pending response past ID reuse and inject a fault on each of the 64 channels in turn.

**Pass criterion** · The host identifies the failed stack and source channel, resolves committed work and isolates the fault. Late replies never satisfy a new request. Healthy stacks keep progressing.

**Save for review** · DMA completion history, ID generations, error logs and progress counters per stack

Example · [sys/S34](IP-sys-S34.md) → [Needs evidence](V-sys-S34.md) → [system](PNR-system.md) · Separate scope

## Baseline review · 8 requirements

8 need evidence

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [sys/S31](IP-sys-S31.md) | [soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) | Drop the link partway through a transfer and check that firmware can tell which data was committed. | [Needs evidence](V-sys-S31.md) | [system](PNR-system.md) · Separate scope |
| [sys/S32](IP-sys-S32.md) | [soc.md L270](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L270) · [soc.md L290](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L290) | Delay an old response until its ID is reused. The new transaction must never receive that response. | [Needs evidence](V-sys-S32.md) | [system](PNR-system.md) · Separate scope |
| [sys/S33](IP-sys-S33.md) | [soc.md L270](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L270) · [soc.md L284](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L284) | Hold a response across a step boundary and check that it cannot complete work for the next group. | [Needs evidence](V-sys-S33.md) | [system](PNR-system.md) · Separate scope |
| [sys/S34](IP-sys-S34.md) | [soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265) · [hbf_die.md L12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L12) | Take one stack offline, report its state and measure which operations can still run on the remaining stacks. | [Needs evidence](V-sys-S34.md) | [system](PNR-system.md) · Separate scope |
| [sys/S35](IP-sys-S35.md) | [soc.md L346](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L346) · [hbf_die.md L12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L12) | Inject a fault on each channel and verify that the host receives the right source, address and status. | [Needs evidence](V-sys-S35.md) | [system](PNR-system.md) · Separate scope |
| [sys/S36](IP-sys-S36.md) | [soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265) · [soc.md L270](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L270) | Run competing workloads for an extended period and measure service latency and starvation. | [Needs evidence](V-sys-S36.md) | [system](PNR-system.md) · Separate scope |
| [sys/S37](IP-sys-S37.md) | [soc.md L290](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L290) · [hbf_test.md L20](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L20) | Review each crossing and exercise reset release at different clock phases. | [Needs evidence](V-sys-S37.md) | [system](PNR-system.md) · Separate scope |
| [sys/S38](IP-sys-S38.md) | [hbf_die.md L162](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L162) · [soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265) | Mix supported and unsupported revisions. Confirm that firmware detects the interface version before enabling traffic. | [Needs evidence](V-sys-S38.md) | [system](PNR-system.md) · Separate scope |

## 설계 기록 · 출하 조건과 장애 격리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → SS-QUAL

신뢰성과 제조 이력을 확인하고 전체 시스템에서 늦은 응답과 부분 고장을 격리한다.

8건 · gap 8

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [sys/S31](IP-sys-S31.md) | 미완료 DMA와 링크 단절의 원자성 | partial | [gap](V-sys-S31.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S32](IP-sys-S32.md) | 늦은 응답과 재사용 ID 분리 | partial | [gap](V-sys-S32.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S33](IP-sys-S33.md) | 스텝 경계의 그룹 번호 재사용 | partial | [gap](V-sys-S33.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S34](IP-sys-S34.md) | 한 스택의 장애 격리와 부분 운전 | partial | [gap](V-sys-S34.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S35](IP-sys-S35.md) | 64개 채널 전체의 데이터 오류 전파 | partial | [gap](V-sys-S35.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S36](IP-sys-S36.md) | 혼합 부하 QoS와 장시간 진행 | partial | [gap](V-sys-S36.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S37](IP-sys-S37.md) | 클록·리셋 도메인 경계 전수 점검 | partial | [gap](V-sys-S37.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S38](IP-sys-S38.md) | 생산 리비전 혼합과 인터페이스 식별 | unknown | [gap](V-sys-S38.md) | [system · 별도 판정](PNR-system.md) |
