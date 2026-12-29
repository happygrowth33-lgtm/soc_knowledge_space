# Test each core die with a loopback

**Micro Architecture Planning** · [MA-TSV-DIAG · Vertical wire diagnostics](../microarchitecture/MA-TSV-DIAG.md)

`IP-tsv-T09` · [Guide](../guide.md) · [Design status](../../index.html)

Route a known pattern back from the selected die and verify the returned data and identity.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T09)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → IP-tsv-T09 → [V-tsv-T09](V-tsv-T09.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L33)

Review the [subsystem test](SS-TSV.md) and [Needs evidence](V-tsv-T09.md) for this requirement.

## 설계 기록 · 코어 다이 루프백

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → `tsv/T09` → [검증 gap](V-tsv-T09.md)

## 판정할 조건

진단 모드에서 코어가 받은 패턴을 올바른 경로로 반환하며 정상 매체 동작을 유발하지 않는다.

## 출처

HBF_TEST.L30.4 · HBF_TEST.L33.1

## 구현 기준선

`absent` · 코어 다이 측 루프백 래퍼가 필요하다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T09.md) → [missing · 별도 판정](PNR-missing.md)
