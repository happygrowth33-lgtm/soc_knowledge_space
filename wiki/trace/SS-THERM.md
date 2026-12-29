# Thermal control

`SS-THERM` · [Guide](../guide.md) · [Design status](../../index.html)

Respond to heat and sensor failures by throttling traffic, raising an alarm or shutting down safely.

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → SS-THERM · [Open this subsystem](../../index.html#arch/SS-THERM)

## Sources and test procedure

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.107](../../raw/hbf.pdf#page=107)

**Test setup** · Sweep temperature through each configured threshold in both directions with reads and writes in flight. Check cooling and delayed interrupt service.

**Pass criterion** · The reported state and rate limits match the configured thresholds. Sideband access remains available in severe throttling. Traffic resumes only under the defined recovery conditions.

**Save for review** · Sensor readings, TMON, CATTRIP, throughput over time and status of outstanding commands

Example · [need/heat](IP-hbf-heat.md) → [Needs evidence](V-hbf-heat.md) → [hbf_mgt](PNR-hbf_mgt.md) · Block accepted / [hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted

## Baseline review · 9 requirements

5 need evidence · 4 passed

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [need/heat](IP-hbf-heat.md) | [hbf_requirements.toml L291](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L291) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [+5 more](IP-hbf-heat.md) | Check the rate limits, temperature thresholds and recovery behavior as the stack warms up and cools down. | [Needs evidence](V-hbf-heat.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted |
| [need/cattrip](IP-hbf-cattrip.md) | [hbf_requirements.toml L297](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L297) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [+4 more](IP-hbf-cattrip.md) | Overheat the base and core dies separately. Check when the alarm rises, how long it stays active and how reset clears it. | [Needs evidence](V-hbf-cattrip.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted |
| [sys/S08](IP-sys-S08.md) | [HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) | Compare sensor values with a calibrated reference across the supported operating range. | [Needs evidence](V-sys-S08.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted |
| [sys/S09](IP-sys-S09.md) | [HBF 0.7.0 p.107](../../raw/hbf.pdf#page=107) · [HBF 0.7.0 p.108](../../raw/hbf.pdf#page=108) | Cross each threshold in both directions and verify the selected thermal state and recovery point. | [Passed](V-sys-S09.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted |
| [sys/S10](IP-sys-S10.md) | [hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151) · [HBF 0.7.0 p.107](../../raw/hbf.pdf#page=107) | Trip the alarm at each sensor and check the latch and release behavior around reset. | [Passed](V-sys-S10.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted |
| [sys/S11](IP-sys-S11.md) | [hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151) | Compare the calculated traffic allowance and update interval with the programmed settings. | [Passed](V-sys-S11.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted |
| [sys/S12](IP-sys-S12.md) | [hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151) | Reset one channel under load and verify the new allowance across the remaining channels. | [Passed](V-sys-S12.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted |
| [sys/S13](IP-sys-S13.md) | [HBF 0.7.0 p.107](../../raw/hbf.pdf#page=107) | Remove cooling under load and record the order of throttling, alarms and shutdown. | [Needs evidence](V-sys-S13.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[package](PNR-package.md) · Separate scope |
| [sys/S14](IP-sys-S14.md) | [HBF 0.7.0 p.21](../../raw/hbf.pdf#page=21) | Stop a sensor or delay its updates and verify that the controller enters the specified safe state. | [Needs evidence](V-sys-S14.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[package](PNR-package.md) · Separate scope |

## 설계 기록 · 온도 제어

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → SS-THERM

온도와 센서 오류에 따라 전송량을 제한하고 과열을 알리거나 안전하게 종료한다.

9건 · gap 5 · pass 4

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/heat](IP-hbf-heat.md) | 온도 단계별 제어 | full | [gap](V-hbf-heat.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [need/cattrip](IP-hbf-cattrip.md) | 과열 경보와 상태 유지 | partial | [gap](V-hbf-cattrip.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S08](IP-sys-S08.md) | 동작 접합온도와 센서 판독 | partial | [gap](V-sys-S08.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S09](IP-sys-S09.md) | 온도 경계의 스로틀 상태 전이 | full | [pass](V-sys-S09.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S10](IP-sys-S10.md) | 과열 경보 유지와 해제 | full | [pass](V-sys-S10.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S11](IP-sys-S11.md) | 제한 비율 계산과 제어 주기 | full | [pass](V-sys-S11.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S12](IP-sys-S12.md) | 채널 리셋 후 제한 비율 재균형 | full | [pass](V-sys-S12.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S13](IP-sys-S13.md) | 냉각 상실 시 패키지 안전 종료 | partial | [gap](V-sys-S13.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [package · 별도 판정](PNR-package.md) |
| [sys/S14](IP-sys-S14.md) | 센서 고장과 갱신 지연 대응 | partial | [gap](V-sys-S14.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [package · 별도 판정](PNR-package.md) |
