# Vertical connections

`SS-TSV` · [Guide](../guide.md) · [Design status](../../index.html)

Keep data aligned with its tags and identify the type and location of a failed connection.

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → SS-TSV · [Open this subsystem](../../index.html#arch/SS-TSV)

## Sources and test procedure

[HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30)

**Test setup** · Send walking patterns in both directions and inject each single fault into a known vertical signal while unrelated planes transfer data.

**Pass criterion** · Diagnostics identify the failed signal and location. Correct paths retain bit order and tags. A fault on one plane leaves unaffected traffic intact.

**Save for review** · Expected pin map, injected location and fault type, returned diagnostic and captured data

Example · [tsv/T04](IP-tsv-T04.md) → [Needs evidence](V-tsv-T04.md) → [missing](PNR-missing.md) · Separate scope

## Baseline review · 9 requirements

6 need evidence · 3 passed

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [tsv/T01](IP-tsv-T01.md) | [hbf_die.md L75](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L75) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18) | Send known patterns in both directions and compare every bit at the receiving die. | [Passed](V-tsv-T01.md) | [hbf_die_pins](PNR-hbf_die_pins.md) · Block accepted<br>[hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[package](PNR-package.md) · Separate scope |
| [tsv/T02](IP-tsv-T02.md) | [hbf_die.md L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L92) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18) | Hold each request through a stall and verify that it reaches the selected die exactly once. | [Passed](V-tsv-T02.md) | [hbf_die_pins](PNR-hbf_die_pins.md) · Block accepted<br>[hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[package](PNR-package.md) · Separate scope |
| [tsv/T03](IP-tsv-T03.md) | [hbf_die.md L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L76) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18) | Reset each interface independently and verify that unrelated planes keep their state. | [Passed](V-tsv-T03.md) | [hbf_die_pins](PNR-hbf_die_pins.md) · Block accepted<br>[hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[package](PNR-package.md) · Separate scope |
| [tsv/T04](IP-tsv-T04.md) | [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) | Inject a fault between the base and core dies. The reported position must match the injected wire. | [Needs evidence](V-tsv-T04.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T05](IP-tsv-T05.md) | [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L33) | Exercise both signal values on every path and verify that the diagnostic identifies opens and stuck signals. | [Needs evidence](V-tsv-T05.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T06](IP-tsv-T06.md) | [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L33) | Drive adjacent wires in opposite directions and check that the diagnostic identifies the affected pair. | [Needs evidence](V-tsv-T06.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T07](IP-tsv-T07.md) | [hbf_test.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L33) | Vary the fault duration and frequency and measure the smallest event the test can detect. | [Needs evidence](V-tsv-T07.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T08](IP-tsv-T08.md) | [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) | Break a diagnostic control wire and confirm that the redundant path still works. | [Needs evidence](V-tsv-T08.md) | [missing](PNR-missing.md) · Separate scope |
| [tsv/T09](IP-tsv-T09.md) | [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L33) | Route a known pattern back from the selected die and verify the returned data and identity. | [Needs evidence](V-tsv-T09.md) | [missing](PNR-missing.md) · Separate scope |

## 설계 기록 · 수직 연결과 진단

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → SS-TSV

데이터·태그 정렬을 보존하고 고장 종류와 위치를 식별한다.

9건 · gap 6 · pass 3

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [tsv/T01](IP-tsv-T01.md) | 양방향 데이터와 비트 순서 | full | [pass](V-tsv-T01.md) | [hbf_die_pins · accepted](PNR-hbf_die_pins.md) / [hbf_cmd · accepted](PNR-hbf_cmd.md) / [package · 별도 판정](PNR-package.md) |
| [tsv/T02](IP-tsv-T02.md) | 정체 중 명령 무손실 전달 | full | [pass](V-tsv-T02.md) | [hbf_die_pins · accepted](PNR-hbf_die_pins.md) / [hbf_cmd · accepted](PNR-hbf_cmd.md) / [package · 별도 판정](PNR-package.md) |
| [tsv/T03](IP-tsv-T03.md) | 경로별 리셋과 플레인 상태 분리 | full | [pass](V-tsv-T03.md) | [hbf_die_pins · accepted](PNR-hbf_die_pins.md) / [hbf_cmd · accepted](PNR-hbf_cmd.md) / [package · 별도 판정](PNR-package.md) |
| [tsv/T04](IP-tsv-T04.md) | 베이스·코어 사이 불량 TSV 위치 검출 | absent | [gap](V-tsv-T04.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T05](IP-tsv-T05.md) | 단선과 고정값 고장 검출 | absent | [gap](V-tsv-T05.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T06](IP-tsv-T06.md) | 인접 TSV 브리지 검출 | absent | [gap](V-tsv-T06.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T07](IP-tsv-T07.md) | 간헐 불량선 검출 민감도 | absent | [gap](V-tsv-T07.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T08](IP-tsv-T08.md) | 진단 제어선 이중화 | absent | [gap](V-tsv-T08.md) | [missing · 별도 판정](PNR-missing.md) |
| [tsv/T09](IP-tsv-T09.md) | 코어 다이 루프백 | absent | [gap](V-tsv-T09.md) | [missing · 별도 판정](PNR-missing.md) |
