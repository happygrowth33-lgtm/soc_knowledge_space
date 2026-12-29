# Build and repair the die stack

`SOC-05` · [Guide](../guide.md) · [Design status](../../index.html)

Find faulty vertical connections, apply repairs at both ends and confirm that the repair survives a restart. Verify the package under load.

Architecture goal · [ARD-05](ARD-05.md)

| Subsystem | What it must do |
| --- | --- |
| [Vertical connections](SS-TSV.md) | Keep data aligned with its tags and identify the type and location of a failed connection. |
| [Lane repair](SS-REPAIR.md) | Apply the same repair map at both ends and check it again after a restart. |
| [Die and package](SS-PKG.md) | Check the fit, timing, power and thermal limits of the assembled package. |

## How to verify this SoC requirement

[HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.86](../../raw/hbf.pdf#page=86) · [HBF 0.7.0 p.110](../../raw/hbf.pdf#page=110) · [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34)

Inject every single-wire fault in a repair group. Read the map at both ends, restart and verify the first transfer. When faults exceed spare capacity, prevent use of the bad path and report which group failed. Check the assembled pin map against package data.

36 requirements across 3 subsystems · 1 deferred · 32 need evidence · 3 passed

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-TSV · Vertical connections](SS-TSV.md) | [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) | [tsv/T04](IP-tsv-T04.md) | Diagnostics identify the failed signal and location. Correct paths retain bit order and tags. A fault on one plane leaves unaffected traffic intact. | [Needs evidence](V-tsv-T04.md) | [missing](PNR-missing.md) · Separate scope |
| [SS-REPAIR · Lane repair](SS-REPAIR.md) | [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34) | [tsv/T11](IP-tsv-T11.md) | One fault maps to exactly one spare at both ends before traffic starts. Multiple faults beyond capacity raise an explicit failure and block the damaged path. | [Needs evidence](V-tsv-T11.md) | [missing](PNR-missing.md) · Separate scope |
| [SS-PKG · Die and package](SS-PKG.md) | [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18) · [HBF 0.7.0 p.110](../../raw/hbf.pdf#page=110) · [hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34) | [tsv/T23](IP-tsv-T23.md) | Every required signal reaches its intended endpoint without a short or open. Record resistance change against the agreed assembly limits. Missing limits keep qualification open. | [Needs evidence](V-tsv-T23.md) | [package](PNR-package.md) · Separate scope |

Open question · Obtain the assembly netlist, measured vertical interconnect behavior and thermal cycling results. Block routing cannot establish continuity or yield in the finished package.

## 설계 기록 · 적층, TSV와 물리 통합

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → SOC-05

수직 연결 순서, 불량선 진단, 수리 표의 원자성과 재기동을 검증한다. 제조·조립 조건에서 지연, 전류, 열과 수율의 근거를 확보한다.

32+1 예비선은 프로젝트 제안이다. 단일 블록 배치·배선과 완성 다이 또는 패키지 검증을 구분한다.

## 하위 검증 기준선

36건 · deferred 1 · gap 32 · pass 3

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [수직 연결과 진단](SS-TSV.md) | 데이터·태그 정렬을 보존하고 고장 종류와 위치를 식별한다. | 9 |
| [TSV 수리](SS-REPAIR.md) | 양단에 같은 수리 표를 안전하게 적용한다. 복구 불가능한 결함에서 정지하고 결과를 보고한다. | 14 |
| [다이와 패키지](SS-PKG.md) | 배치 제약, 전기·열 여유, 정렬, 접합과 신뢰성의 한계를 실측과 물리 설계로 교차 확인한다. | 13 |
