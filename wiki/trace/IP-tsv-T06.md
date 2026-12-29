# Detect shorts between neighboring wires

**Micro Architecture Planning** · [MA-TSV-DIAG · Vertical wire diagnostics](../microarchitecture/MA-TSV-DIAG.md)

`IP-tsv-T06` · [Guide](../guide.md) · [Design status](../../index.html)

Drive adjacent wires in opposite directions and check that the diagnostic identifies the affected pair.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T06)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → IP-tsv-T06 → [V-tsv-T06](V-tsv-T06.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L33)

Review the [subsystem test](SS-TSV.md) and [Needs evidence](V-tsv-T06.md) for this requirement.

## 설계 기록 · 인접 TSV 브리지 검출

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → `tsv/T06` → [검증 gap](V-tsv-T06.md)

## 판정할 조건

인접선 단락 시 영향을 받은 두 선을 기록하고 정상으로 판정하지 않는다.

## 출처

HBF_TEST.L30.4 · HBF_TEST.L33.1

## 구현 기준선

`absent` · 실제 인접선 목록과 단락 모델이 필요하다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T06.md) → [missing · 별도 판정](PNR-missing.md)
