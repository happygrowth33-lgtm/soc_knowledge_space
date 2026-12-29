# Start and operate the device safely

`SOC-06` · [Guide](../guide.md) · [Design status](../../index.html)

Check startup, shutdown, temperature limits and access rules. Isolate failures and define the tests each unit needs before shipment.

Architecture goal · [ARD-06](ARD-06.md)

| Subsystem | What it must do |
| --- | --- |
| [Device management](SS-MGMT.md) | Expose settings, errors, interrupts and management commands to firmware. |
| [Power and reset](SS-POWER.md) | Wait for stable power and clocks before startup. Preserve data across shutdown and reset. |
| [Thermal control](SS-THERM.md) | Respond to heat and sensor failures by throttling traffic, raising an alarm or shutting down safely. |
| [Test and access control](SS-TEST.md) | Check permissions for debug, tests and updates. Prevent conflicting operations. |
| [Product qualification](SS-QUAL.md) | Check manufacturing records and isolate delayed responses and partial failures. |

## How to verify this SoC requirement

[HBF 0.7.0 p.65](../../raw/hbf.pdf#page=65) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85) · [HBF 0.7.0 p.90](../../raw/hbf.pdf#page=90) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265)

Vary reset and power timing, inject a thermal event and fail a stack under load. Reject traffic before readiness, preserve acknowledged data after orderly shutdown and keep healthy channels making progress. No stale response may complete a reused ID.

50 requirements across 5 subsystems · 2 blocked · 4 deferred · 36 need evidence · 8 passed

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-MGMT · Device management](SS-MGMT.md) | [HBF 0.7.0 p.65](../../raw/hbf.pdf#page=65) · [HBF 0.7.0 p.69](../../raw/hbf.pdf#page=69) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) | [need/mmio](IP-hbf-mmio.md) | Every supported access matches the field definition. Writing one clears only handled ISTAT causes. Writing zero clears TMON.CES. A concurrent cause is retained. | [Passed](V-hbf-mmio.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [SS-POWER · Power and reset](SS-POWER.md) | [HBF 0.7.0 p.70](../../raw/hbf.pdf#page=70) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85) | [need/power_up](IP-hbf-power_up.md) | No flash request is accepted early. A healthy channel meets BUCCAP.TO, 500 ms in this configuration. Failure on one channel leaves the others available. | [Blocked](V-hbf-power_up.md) | [hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted<br>[hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [SS-THERM · Thermal control](SS-THERM.md) | [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.107](../../raw/hbf.pdf#page=107) | [need/heat](IP-hbf-heat.md) | The reported state and rate limits match the configured thresholds. Sideband access remains available in severe throttling. Traffic resumes only under the defined recovery conditions. | [Needs evidence](V-hbf-heat.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted |
| [SS-TEST · Test and access control](SS-TEST.md) | [HBF 0.7.0 p.90](../../raw/hbf.pdf#page=90) · [HBF 0.7.0 p.98](../../raw/hbf.pdf#page=98) · [hbf_test.md L14](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L14) | [sys/S15](IP-sys-S15.md) | Only the chosen channel responds. Conflicting operations cannot corrupt live state. Normal operations resume after the documented exit sequence. | [Needs evidence](V-sys-S15.md) | [missing](PNR-missing.md) · Separate scope |
| [SS-QUAL · Product qualification](SS-QUAL.md) | [soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265) · [hbf_die.md L12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L12) | [sys/S34](IP-sys-S34.md) | The host identifies the failed stack and source channel, resolves committed work and isolates the fault. Late replies never satisfy a new request. Healthy stacks keep progressing. | [Needs evidence](V-sys-S34.md) | [system](PNR-system.md) · Separate scope |

Open question · Power-up and soft reset passed the recorded RTL scenarios. Qualify full-scale operation, real supply ramps and temperature limits. Resolve optional self-test and security scope.

## 29 December engineering tests

These results cover the stated scenarios. The original review counts remain above.

| Check | Retest | What ran |
| --- | --- | --- |
| [need/power_up](V-hbf-power_up.md) | Scenario passed | The power sequence, missing-step checks and READY tests passed. Two real channel RTL instances reached READY 144,400 ns after link startup in the reduced integration setup. |
| [need/soft_reset](V-hbf-soft_reset.md) | Scenario passed | The three BUCR types, resets with pending commands, warm reset and reset before READY passed in the recorded benches. The two-channel test read back data after reset. |

[Open the run report](../../runs/2026-12-29-retry/README.md) · [All follow-ups](../retests.md)

## Read directory evidence · 2026-12-30

Open a verification record to see what each test covers. Shared tests appear under each related requirement.

| Requirement | Verification | Test logs |
| --- | --- | --- |
| [need/power_up](IP-hbf-power_up.md) | [Checks and limits](V-hbf-power_up.md) | [DIR-CHANNEL](../../runs/2026-12-30-directory/sim/channel.log) |
| [need/soft_reset](IP-hbf-soft_reset.md) | [Checks and limits](V-hbf-soft_reset.md) | [DIR-CHANNEL](../../runs/2026-12-30-directory/sim/channel.log) |

[Experiment and limitations](../../runs/2026-12-30-directory/README.md) · [Directory timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 기동, 운영, 시험과 출하

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → SOC-06

리셋·전원·온도·관리 경로의 상태 전이를 검증하고 자가시험, 접근 제어, 출하 선별과 장애 격리 조건을 확정한다.

미채택 기능의 범위 승인, PVT·ESD·열 실측과 생산 추적 자료가 필요하다.

## 하위 검증 기준선

50건 · blocked 2 · deferred 4 · gap 36 · pass 8

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [관리와 레지스터](SS-MGMT.md) | 관리 명령, 설정, 오류 로그, 인터럽트와 사이드밴드의 가시성을 검증한다. | 8 |
| [전원·리셋](SS-POWER.md) | 전원 레일과 기준 클록의 조건을 만족한 뒤 기동하고 리셋 또는 종료 때 데이터를 보존한다. | 11 |
| [온도 제어](SS-THERM.md) | 온도와 센서 오류에 따라 전송량을 제한하고 과열을 알리거나 안전하게 종료한다. | 9 |
| [자가시험과 접근 제어](SS-TEST.md) | 시험·디버그·업데이트 권한을 검증하고 비인가 접근과 파괴적 동시 실행을 막는다. | 14 |
| [출하 조건과 장애 격리](SS-QUAL.md) | 신뢰성과 제조 이력을 확인하고 전체 시스템에서 늦은 응답과 부분 고장을 격리한다. | 8 |
