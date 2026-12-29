# Test and access control

`SS-TEST` · [Guide](../guide.md) · [Design status](../../index.html)

Check permissions for debug, tests and updates. Prevent conflicting operations.

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → SS-TEST · [Open this subsystem](../../index.html#arch/SS-TEST)

## Sources and test procedure

[HBF 0.7.0 p.90](../../raw/hbf.pdf#page=90) · [HBF 0.7.0 p.98](../../raw/hbf.pdf#page=98) · [hbf_test.md L14](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L14)

**Test setup** · Select one channel through IEEE 1500 for each supported instruction. Attempt a conflicting mission-mode transaction and then exit test mode.

**Pass criterion** · Only the chosen channel responds. Conflicting operations cannot corrupt live state. Normal operations resume after the documented exit sequence.

**Save for review** · Instruction and channel selection log, test pin capture and post-test readback

Example · [sys/S15](IP-sys-S15.md) → [Needs evidence](V-sys-S15.md) → [missing](PNR-missing.md) · Separate scope

## Baseline review · 14 requirements

4 deferred · 9 need evidence · 1 passed

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [need/admin_bist](IP-hbf-admin_bist.md) | [hbf_requirements.toml L216](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L216) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.47](../../raw/hbf.pdf#page=47) · [+3 more](IP-hbf-admin_bist.md) | Check pattern writes, scanning, fault detection and reporting against the vendor test plan. Record the decision if the feature is omitted. | [Deferred](V-hbf-admin_bist.md) | [optional](PNR-optional.md) · Separate scope |
| [need/test_ports](IP-hbf-test_ports.md) | [hbf_requirements.toml L305](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L305) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [+19 more](IP-hbf-test_ports.md) | Check IEEE 1500 and direct access for pin selection, channel isolation, locking, reset and timing in the chosen product configuration. | [Deferred](V-hbf-test_ports.md) | [optional](PNR-optional.md) · Separate scope |
| [need/firmware](IP-hbf-firmware.md) | [hbf_requirements.toml L311](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L311) · [HBF 0.7.0 p.101](../../raw/hbf.pdf#page=101) · [HBF 0.7.0 p.102](../../raw/hbf.pdf#page=102) · [+1 more](IP-hbf-firmware.md) | If downloads are supported, check image transfer, activation and recovery after an interruption. Record the product’s support decision. | [Deferred](V-hbf-firmware.md) | [optional](PNR-optional.md) · Separate scope |
| [need/security](IP-hbf-security.md) | [hbf_requirements.toml L317](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L317) · [HBF 0.7.0 p.124](../../raw/hbf.pdf#page=124) | Check access to keys, startup erase and completion reporting for the features selected for this product. | [Deferred](V-hbf-security.md) | [optional](PNR-optional.md) · Separate scope |
| [sys/S15](IP-sys-S15.md) | [hbf_test.md L14](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L14) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) | Exercise each instruction and verify that only the addressed channel responds. | [Needs evidence](V-sys-S15.md) | [missing](PNR-missing.md) · Separate scope |
| [sys/S16](IP-sys-S16.md) | [HBF 0.7.0 p.89](../../raw/hbf.pdf#page=89) | Set the access lock and check that subsequent requests cannot clear it before the permitted reset. | [Passed](V-sys-S16.md) | [missing](PNR-missing.md) · Separate scope |
| [sys/S17](IP-sys-S17.md) | [HBF 0.7.0 p.88](../../raw/hbf.pdf#page=88) | Exercise all documented control paths and verify that a disabled test port remains inaccessible. | [Needs evidence](V-sys-S17.md) | [missing](PNR-missing.md) · Separate scope |
| [sys/S18](IP-sys-S18.md) | [hbf_test.md L24](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L24) · [HBF 0.7.0 p.47](../../raw/hbf.pdf#page=47) | Require explicit authorization and exclusive access before a test can modify stored data. | [Needs evidence](V-sys-S18.md) | [missing](PNR-missing.md) · Separate scope |
| [sys/S19](IP-sys-S19.md) | [hbf_test.md L27](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L27) | Write and read the selected test pattern and compare the data outside the test region before and after. | [Needs evidence](V-sys-S19.md) | [missing](PNR-missing.md) · Separate scope |
| [sys/S20](IP-sys-S20.md) | [hbf_test.md L28](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L28) | Confirm that a diagnostic read reports faults without changing stored data. | [Needs evidence](V-sys-S20.md) | [missing](PNR-missing.md) · Separate scope |
| [sys/S21](IP-sys-S21.md) | [HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100) · [HBF 0.7.0 p.104](../../raw/hbf.pdf#page=104) · [HBF 0.7.0 p.105](../../raw/hbf.pdf#page=105) | Force a timeout, report the fault and verify that the channel can return to service safely. | [Needs evidence](V-sys-S21.md) | [missing](PNR-missing.md) · Separate scope |
| [sys/S22](IP-sys-S22.md) | [HBF 0.7.0 p.103](../../raw/hbf.pdf#page=103) | Check image validation and recovery when an update fails or power is interrupted. | [Needs evidence](V-sys-S22.md) | [missing](PNR-missing.md) · Separate scope |
| [sys/S23](IP-sys-S23.md) | [HBF 0.7.0 p.88](../../raw/hbf.pdf#page=88) · [HBF 0.7.0 p.124](../../raw/hbf.pdf#page=124) | Check that a device leaving manufacturing exposes only the debug functions allowed for its lifecycle state. | [Needs evidence](V-sys-S23.md) | [missing](PNR-missing.md) · Separate scope |
| [sys/S24](IP-sys-S24.md) | [HBF 0.7.0 p.124](../../raw/hbf.pdf#page=124) | Check the selected persistence and erase policy before the host can read from the device again. | [Needs evidence](V-sys-S24.md) | [missing](PNR-missing.md) · Separate scope |

## 설계 기록 · 자가시험과 접근 제어

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → SS-TEST

시험·디버그·업데이트 권한을 검증하고 비인가 접근과 파괴적 동시 실행을 막는다.

14건 · deferred 4 · gap 9 · pass 1

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/admin_bist](IP-hbf-admin_bist.md) | 내장 자가 시험 | deferred | [deferred](V-hbf-admin_bist.md) | [optional · 별도 판정](PNR-optional.md) |
| [need/test_ports](IP-hbf-test_ports.md) | IEEE 1500과 직접 접근 시험 포트 | deferred | [deferred](V-hbf-test_ports.md) | [optional · 별도 판정](PNR-optional.md) |
| [need/firmware](IP-hbf-firmware.md) | 펌웨어 다운로드 | deferred | [deferred](V-hbf-firmware.md) | [optional · 별도 판정](PNR-optional.md) |
| [need/security](IP-hbf-security.md) | 암호화와 기동 시 소거 | deferred | [deferred](V-hbf-security.md) | [optional · 별도 판정](PNR-optional.md) |
| [sys/S15](IP-sys-S15.md) | IEEE 1500 명령 선택과 채널 격리 | absent | [gap](V-sys-S15.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S16](IP-sys-S16.md) | DA 접근 잠금 유지 | full | [pass](V-sys-S16.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S17](IP-sys-S17.md) | DA 비활성 조건에서 우회 접근 차단 | partial | [gap](V-sys-S17.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S18](IP-sys-S18.md) | 파괴성 자가시험의 실행 승인과 배타성 | absent | [gap](V-sys-S18.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S19](IP-sys-S19.md) | 범위 지정 기록·판독 자가시험 | absent | [gap](V-sys-S19.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S20](IP-sys-S20.md) | 비파괴 읽기 상태 검사 | absent | [gap](V-sys-S20.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S21](IP-sys-S21.md) | 자가시험 무응답 복구 | absent | [gap](V-sys-S21.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S22](IP-sys-S22.md) | 검증되지 않은 펌웨어의 활성화 방지 | absent | [gap](V-sys-S22.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S23](IP-sys-S23.md) | 출하 후 디버그 권한 전환 | unknown | [gap](V-sys-S23.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S24](IP-sys-S24.md) | 전원 차단 후 모델 데이터 보호 | unknown | [gap](V-sys-S24.md) | [missing · 별도 판정](PNR-missing.md) |
