# Start and operate the device safely

`ARD-06` · [Guide](../guide.md) · [Design status](../../index.html)

Check startup, shutdown, temperature limits and access rules. Isolate failures and define the tests each unit needs before shipment.

SoC requirement · [SOC-06](SOC-06.md)

## Can firmware start, monitor and recover a partially failed device?

The controller must keep a healthy stack usable while another channel starts, throttles or fails. Firmware needs a reliable way to distinguish a slow request from a failed operation.

**Source references** · [HBF 0.7.0 p.65](../../raw/hbf.pdf#page=65) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85) · [HBF 0.7.0 p.90](../../raw/hbf.pdf#page=90) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265)

### Operating conditions

Observe reset, supply and clock sequencing, readiness, management registers, interrupts, temperature limits and test modes. Treat the 500 ms channel timeout in the reviewed configuration separately from the controller’s own polling deadlines.

### What must pass

Vary reset and power timing, inject a thermal event and fail a stack under load. Reject traffic before readiness, preserve acknowledged data after orderly shutdown and keep healthy channels making progress. No stale response may complete a reused ID.

### Firmware responsibilities

Snapshot BUCSTS, ISTAT, IMASK and TMON before clearing causes. Write one to clear handled ISTAT bits. Write zero to clear TMON.CES. Preserve the reset cause and the first transaction after recovery.

### What remains open

Power-up and soft reset passed the recorded RTL scenarios. Qualify full-scale operation, real supply ramps and temperature limits. Resolve optional self-test and security scope.

## From the SoC to the physical blocks

50 requirements across 5 subsystems · 2 blocked · 4 deferred · 36 need evidence · 8 passed

**Blocked reviews** · [need/soft_reset](V-hbf-soft_reset.md) · [need/power_up](V-hbf-power_up.md)

Each subsystem has one example below. Open it for its full IP list, test evidence and layout history.

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-MGMT · Device management](SS-MGMT.md) | [HBF 0.7.0 p.65](../../raw/hbf.pdf#page=65) · [HBF 0.7.0 p.69](../../raw/hbf.pdf#page=69) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) | [need/mmio](IP-hbf-mmio.md) | Every supported access matches the field definition. Writing one clears only handled ISTAT causes. Writing zero clears TMON.CES. A concurrent cause is retained. | [Passed](V-hbf-mmio.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [SS-POWER · Power and reset](SS-POWER.md) | [HBF 0.7.0 p.70](../../raw/hbf.pdf#page=70) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85) | [need/power_up](IP-hbf-power_up.md) | No flash request is accepted early. A healthy channel meets BUCCAP.TO, 500 ms in this configuration. Failure on one channel leaves the others available. | [Blocked](V-hbf-power_up.md) | [hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted<br>[hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [SS-THERM · Thermal control](SS-THERM.md) | [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.107](../../raw/hbf.pdf#page=107) | [need/heat](IP-hbf-heat.md) | The reported state and rate limits match the configured thresholds. Sideband access remains available in severe throttling. Traffic resumes only under the defined recovery conditions. | [Needs evidence](V-hbf-heat.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted |
| [SS-TEST · Test and access control](SS-TEST.md) | [HBF 0.7.0 p.90](../../raw/hbf.pdf#page=90) · [HBF 0.7.0 p.98](../../raw/hbf.pdf#page=98) · [hbf_test.md L14](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L14) | [sys/S15](IP-sys-S15.md) | Only the chosen channel responds. Conflicting operations cannot corrupt live state. Normal operations resume after the documented exit sequence. | [Needs evidence](V-sys-S15.md) | [missing](PNR-missing.md) · Separate scope |
| [SS-QUAL · Product qualification](SS-QUAL.md) | [soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265) · [hbf_die.md L12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L12) | [sys/S34](IP-sys-S34.md) | The host identifies the failed stack and source channel, resolves committed work and isolates the fault. Late replies never satisfy a new request. Healthy stacks keep progressing. | [Needs evidence](V-sys-S34.md) | [system](PNR-system.md) · Separate scope |

### All physical targets

An IP can use several targets. The recorded stage applies to the reviewed block configuration. Open a target for the original report or the scope of its separate review.

| Target | Place and route | Linked IPs | Reason to review again |
| --- | --- | --- | --- |
| [missing](PNR-missing.md) | Separate scope | 10 | — |
| [optional](PNR-optional.md) | Separate scope | 4 | — |
| [package](PNR-package.md) | Separate scope | 9 | — |
| [system](PNR-system.md) | Separate scope | 8 | — |
| [hbf_boot](PNR-hbf_boot.md) | Block accepted | 1 | — |
| [hbf_die_aon](PNR-hbf_die_aon.md) | Block accepted | 12 | — |
| [hbf_mgt](PNR-hbf_mgt.md) | Block accepted | 16 | — |
| [hbf_sbreg](PNR-hbf_sbreg.md) | Block accepted | 1 | — |
| [hbf_sbreg_host](PNR-hbf_sbreg_host.md) | Block accepted | 1 | — |
| [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) | Clock tree | 1 | Repeat synthesis and routing after changes to the header and CRC input order. |

Related goals · [ARD-02](ARD-02.md) · [ARD-03](ARD-03.md) · [ARD-05](ARD-05.md) · [ARD-10](ARD-10.md)

[All architecture goals](../ARD.md) · [Dashboard](../../index.html#arch/ARD-06)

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

[ARD 초안](../ARD.md)

전원과 열의 한계를 지키며 장치를 운영하고 고장과 권한 위반을 안전하게 처리한다.

## 근거

HBF 관리·전원·열 정의와 시스템 자격 검토표

## 배정된 SoC 요구사항

[SOC-06](SOC-06.md) · 리셋·전원·온도·관리 경로의 상태 전이를 검증하고 자가시험, 접근 제어, 출하 선별과 장애 격리 조건을 확정한다.

## 검토 조건

미채택 기능의 범위 승인, PVT·ESD·열 실측과 생산 추적 자료가 필요하다.
