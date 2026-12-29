# Catch faults that appear intermittently

**Micro Architecture Planning** · [MA-TSV-DIAG · Vertical wire diagnostics](../microarchitecture/MA-TSV-DIAG.md)

`IP-tsv-T07` · [Guide](../guide.md) · [Design status](../../index.html)

Vary the fault duration and frequency and measure the smallest event the test can detect.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T07)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → IP-tsv-T07 → [V-tsv-T07](V-tsv-T07.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L33)

Review the [subsystem test](SS-TSV.md) and [Needs evidence](V-tsv-T07.md) for this requirement.

## 설계 기록 · 간헐 불량선 검출 민감도

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → `tsv/T07` → [검증 gap](V-tsv-T07.md)

## 판정할 조건

1,000비트당 1비트 오류를 넣는 약한 선을 승인된 관찰 길이와 통계적 검출 확률 내에서 판별한다.

## 출처

HBF_TEST.L33.1

## 구현 기준선

`absent` · 주입 빈도는 내부 설계안이다. 양산 판정 시간과 확률 기준은 미정이다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T07.md) → [missing · 별도 판정](PNR-missing.md)
