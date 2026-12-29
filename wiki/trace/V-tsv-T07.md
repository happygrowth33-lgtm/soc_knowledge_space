# Catch faults that appear intermittently

**Micro Architecture Planning** · [MA-TSV-DIAG · Vertical wire diagnostics](../microarchitecture/MA-TSV-DIAG.md)

`V-tsv-T07` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Vary the fault duration and frequency and measure the smallest event the test can detect.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T07)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [IP-tsv-T07](IP-tsv-T07.md) → V-tsv-T07

## Source and evidence

[hbf_test.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L33)

Integration test · [Vertical connections](SS-TSV.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 간헐 불량선 검출 민감도

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [tsv/T07](IP-tsv-T07.md) → V-tsv-T07

**검증 기준선 · gap**

주입 빈도는 내부 설계안이다. 양산 판정 시간과 확률 기준은 미정이다.

다중 시드에서 탐지 지연·미탐률·오탐률의 신뢰구간을 산출하고 제품 한계와 비교한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)
