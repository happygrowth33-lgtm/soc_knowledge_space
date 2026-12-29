# Detect open and stuck wires

**Micro Architecture Planning** · [MA-TSV-DIAG · Vertical wire diagnostics](../microarchitecture/MA-TSV-DIAG.md)

`IP-tsv-T05` · [Guide](../guide.md) · [Design status](../../index.html)

Exercise both signal values on every path and verify that the diagnostic identifies opens and stuck signals.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T05)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → IP-tsv-T05 → [V-tsv-T05](V-tsv-T05.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L33)

Review the [subsystem test](SS-TSV.md) and [Needs evidence](V-tsv-T05.md) for this requirement.

## 설계 기록 · 단선과 고정값 고장 검출

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → `tsv/T05` → [검증 gap](V-tsv-T05.md)

## 판정할 조건

명령·주소·데이터·상태 각 선의 open, stuck-at-0, stuck-at-1을 지정 패턴으로 검출한다.

## 출처

HBF_TEST.L30.4 · HBF_TEST.L33.1

## 구현 기준선

`absent` · 정상 RTL의 비트 전달 시험에는 물리 결함이 주입되지 않았다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T05.md) → [missing · 별도 판정](PNR-missing.md)
