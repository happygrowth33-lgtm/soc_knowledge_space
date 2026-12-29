# Lane repair

`SS-REPAIR` · [Guide](../guide.md) · [Design status](../../index.html)

Apply the same repair map at both ends and check it again after a restart.

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → SS-REPAIR · [Open this subsystem](../../index.html#arch/SS-REPAIR)

## Sources and test procedure

[HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34)

**Test setup** · For the proposed group of 32 signals and one spare, fail each position, restart and read through the repair. Then inject two faults in one group.

**Pass criterion** · One fault maps to exactly one spare at both ends before traffic starts. Multiple faults beyond capacity raise an explicit failure and block the damaged path.

**Save for review** · Repair table at both ends, reported spare count, restart trace and first returned data

Example · [tsv/T11](IP-tsv-T11.md) → [Needs evidence](V-tsv-T11.md) → [missing](PNR-missing.md) · Separate scope

## Baseline review · 14 requirements

1 deferred · 13 need evidence

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [need/tsv](IP-hbf-tsv.md) | [hbf_requirements.toml L190](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L190) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) | Find open or shorted connections, switch both ends to the assigned spare and report any fault that cannot be repaired. | [Deferred](V-hbf-tsv.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T10](IP-tsv-T10.md) | [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) | Check that the repair table assigns no spare twice and reports unmapped faults. | [Needs evidence](V-tsv-T10.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T11](IP-tsv-T11.md) | [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34) | Test every single failure in each proposed group and record the cost of the extra wires. | [Needs evidence](V-tsv-T11.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T12](IP-tsv-T12.md) | [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) | Compare the shift mapping on both dies and repeat the data test after repair. | [Needs evidence](V-tsv-T12.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T13](IP-tsv-T13.md) | [hbf_test.md L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L35) | Inject multiple faults into one repair group and check that the device reports the failure before using the damaged path. | [Needs evidence](V-tsv-T13.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T14](IP-tsv-T14.md) | [hbf_test.md L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L35) | Inject one fault in each of several groups and check that the repairs leave other groups unchanged. | [Needs evidence](V-tsv-T14.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T15](IP-tsv-T15.md) | [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) | Power up with a known repair map and verify the first command uses the repaired lanes. | [Needs evidence](V-tsv-T15.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T16](IP-tsv-T16.md) | [hbf_boot.sv L5](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L5) · [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) | Check that the device can reach the map before it has applied the repairs described in that map. | [Needs evidence](V-tsv-T16.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T17](IP-tsv-T17.md) | [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) | Cut power while saving the table. Recover a complete version on the next boot. | [Needs evidence](V-tsv-T17.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T18](IP-tsv-T18.md) | [hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34) · [hbf_test.md L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L35) | Measure delay and throughput along the repaired path at the worst supported operating conditions. | [Needs evidence](V-tsv-T18.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T19](IP-tsv-T19.md) | [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100) | Read HS_REP_CAP and compare the reported capabilities with the implemented repair paths. | [Needs evidence](V-tsv-T19.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T20](IP-tsv-T20.md) | [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100) | Issue SELF_REP and check the selected channel, operation state and completion response. | [Needs evidence](V-tsv-T20.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T21](IP-tsv-T21.md) | [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100) | Compare SELF_REP_RESULTS with the injected faults and the mapping actually used on the next transfer. | [Needs evidence](V-tsv-T21.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T22](IP-tsv-T22.md) | [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L24](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L24) | Repeat the same fault at boot, through a management command and through self-repair. Compare the reported locations. | [Needs evidence](V-tsv-T22.md) | [missing](PNR-missing.md) · Separate scope |

## 설계 기록 · TSV 수리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → SS-REPAIR

양단에 같은 수리 표를 안전하게 적용한다. 복구 불가능한 결함에서 정지하고 결과를 보고한다.

14건 · deferred 1 · gap 13

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/tsv](IP-hbf-tsv.md) | 불량 수직 연결 검출과 예비선 전환 | deferred | [deferred](V-hbf-tsv.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T10](IP-tsv-T10.md) | 불량선과 예비선의 대응표 | absent | [gap](V-tsv-T10.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T11](IP-tsv-T11.md) | 32개 신호당 예비선 한 개 배정 | absent | [gap](V-tsv-T11.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T12](IP-tsv-T12.md) | 시프트 복구의 양단 일치 | absent | [gap](V-tsv-T12.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T13](IP-tsv-T13.md) | 그룹 내 복수 불량 시 안전 정지 | absent | [gap](V-tsv-T13.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T14](IP-tsv-T14.md) | 그룹 간 복구 독립성 | absent | [gap](V-tsv-T14.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T15](IP-tsv-T15.md) | 전원 인가 시 복구 표 선적용 | absent | [gap](V-tsv-T15.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T16](IP-tsv-T16.md) | 복구 표 자체의 부팅 의존성 | unknown | [gap](V-tsv-T16.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T17](IP-tsv-T17.md) | 복구 표 갱신의 원자성 | unknown | [gap](V-tsv-T17.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T18](IP-tsv-T18.md) | 수리 후 처리량과 배선 지연 | absent | [gap](V-tsv-T18.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T19](IP-tsv-T19.md) | HS_REP_CAP 능력 조회 | absent | [gap](V-tsv-T19.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T20](IP-tsv-T20.md) | SELF_REP 수리 실행 | absent | [gap](V-tsv-T20.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T21](IP-tsv-T21.md) | SELF_REP_RESULTS 판독 | absent | [gap](V-tsv-T21.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T22](IP-tsv-T22.md) | 기동·ADMIN·자가수리의 공통 진단 | absent | [gap](V-tsv-T22.md) | [missing · 별도 판정](PNR-missing.md) |
