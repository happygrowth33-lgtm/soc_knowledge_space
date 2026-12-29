# Power and reset

`SS-POWER` · [Guide](../guide.md) · [Design status](../../index.html)

Wait for stable power and clocks before startup. Preserve data across shutdown and reset.

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → SS-POWER · [Open this subsystem](../../index.html#arch/SS-POWER)

## Sources and test procedure

[HBF 0.7.0 p.70](../../raw/hbf.pdf#page=70) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85)

**Test setup** · Vary voltage confirmation and reset order, hold a channel unready, then cycle power and submit the first legal request.

**Pass criterion** · No flash request is accepted early. A healthy channel meets BUCCAP.TO, 500 ms in this configuration. Failure on one channel leaves the others available.

**Save for review** · Rail and clock traces, reset edges, READY, BUCSTS and timestamps of first traffic

Example · [need/power_up](IP-hbf-power_up.md) → [Blocked](V-hbf-power_up.md) → [hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted / [hbf_boot](PNR-hbf_boot.md) · Block accepted

## Baseline review · 11 requirements

2 blocked · 9 need evidence

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [need/always_on](IP-hbf-always_on.md) | [hbf_requirements.toml L247](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L247) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [+7 more](IP-hbf-always_on.md) | Read the always-on registers before and after power transitions. Check which values reset and which must survive. | [Needs evidence](V-hbf-always_on.md) | [hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted |
| [need/resets](IP-hbf-resets.md) | [hbf_requirements.toml L267](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L267) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) · [+1 more](IP-hbf-resets.md) | Exercise each reset while requests are in flight. Preserve persistent data and keep stale responses out of the next session. | [Needs evidence](V-hbf-resets.md) | [hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted |
| [need/soft_reset](IP-hbf-soft_reset.md) | [hbf_requirements.toml L273](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L273) · [HBF 0.7.0 p.73](../../raw/hbf.pdf#page=73) | Exercise each supported BUCR reset. Check pending requests, retained data, link recovery and the first operation after restart. | [Blocked](V-hbf-soft_reset.md) | [hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted |
| [need/power_up](IP-hbf-power_up.md) | [hbf_requirements.toml L279](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L279) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [+8 more](IP-hbf-power_up.md) | Apply power, clocks and resets in order. Hold traffic until the channel and link have both completed startup. | [Blocked](V-hbf-power_up.md) | [hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted<br>[hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [sys/S01](IP-sys-S01.md) | [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) | Measure the start of every voltage ramp relative to the other rails and reset signals. | [Needs evidence](V-sys-S01.md) | [package](PNR-package.md) · Separate scope |
| [sys/S02](IP-sys-S02.md) | [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) | Measure the slope of each rail during startup and shutdown at the allowed load extremes. | [Needs evidence](V-sys-S02.md) | [package](PNR-package.md) · Separate scope |
| [sys/S03](IP-sys-S03.md) | [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85) | Check the voltage differences between rails as they fall and verify the shutdown sequence. | [Needs evidence](V-sys-S03.md) | [package](PNR-package.md) · Separate scope |
| [sys/S04](IP-sys-S04.md) | [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.21](../../raw/hbf.pdf#page=21) | Verify the pin voltages and isolation while the associated power domains switch on and off. | [Needs evidence](V-sys-S04.md) | [package](PNR-package.md) · Separate scope |
| [sys/S05](IP-sys-S05.md) | [hbf_die.md L163](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L163) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.80](../../raw/hbf.pdf#page=80) · [+1 more](IP-sys-S05.md) | Check the input frequency, internal clock conversion and startup behavior before releasing reset. | [Needs evidence](V-sys-S05.md) | [package](PNR-package.md) · Separate scope |
| [sys/S06](IP-sys-S06.md) | [hbf_die.md L164](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L164) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) | Inject a brownout, block reverse current and verify a clean recovery without stale commands. | [Needs evidence](V-sys-S06.md) | [package](PNR-package.md) · Separate scope |
| [sys/S07](IP-sys-S07.md) | [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.21](../../raw/hbf.pdf#page=21) | Check each strap combination and compare the reported identity with the physical configuration. | [Needs evidence](V-sys-S07.md) | [hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted<br>[package](PNR-package.md) · Separate scope |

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

## 설계 기록 · 전원·리셋

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → SS-POWER

전원 레일과 기준 클록의 조건을 만족한 뒤 기동하고 리셋 또는 종료 때 데이터를 보존한다.

11건 · blocked 2 · gap 9

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/always_on](IP-hbf-always_on.md) | 상시 전원 레지스터 | full | [gap](V-hbf-always_on.md) | [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [need/resets](IP-hbf-resets.md) | 외부 리셋과 데이터 보존 | full | [gap](V-hbf-resets.md) | [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [need/soft_reset](IP-hbf-soft_reset.md) | 레지스터를 통한 리셋 | full | [blocked](V-hbf-soft_reset.md) | [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [need/power_up](IP-hbf-power_up.md) | 전원 인가와 READY 진입 | full | [blocked](V-hbf-power_up.md) | [hbf_die_aon · accepted](PNR-hbf_die_aon.md) / [hbf_boot · accepted](PNR-hbf_boot.md) |
| [sys/S01](IP-sys-S01.md) | 전원 인가 순서와 램프 시작 | partial | [gap](V-sys-S01.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S02](IP-sys-S02.md) | 전원 상승·하강 기울기 | unknown | [gap](V-sys-S02.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S03](IP-sys-S03.md) | 전원 레일 관계와 종료 순서 | unknown | [gap](V-sys-S03.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S04](IP-sys-S04.md) | 고전압 감시 핀과 절연 | unknown | [gap](V-sys-S04.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S05](IP-sys-S05.md) | 외부 기준 클록과 내부 변환 | partial | [gap](V-sys-S05.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S06](IP-sys-S06.md) | 순간 저전압과 역급전 차단 | partial | [gap](V-sys-S06.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S07](IP-sys-S07.md) | 기동 스트랩과 장치 식별 | partial | [gap](V-sys-S07.md) | [hbf_die_aon · accepted](PNR-hbf_die_aon.md) / [package · 별도 판정](PNR-package.md) |
