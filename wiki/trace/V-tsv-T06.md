# Detect shorts between neighboring wires

**Micro Architecture Planning** · [MA-TSV-DIAG · Vertical wire diagnostics](../microarchitecture/MA-TSV-DIAG.md)

`V-tsv-T06` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Drive adjacent wires in opposite directions and check that the diagnostic identifies the affected pair.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T06)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [IP-tsv-T06](IP-tsv-T06.md) → V-tsv-T06

## Source and evidence

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L33)

Integration test · [Vertical connections](SS-TSV.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 인접 TSV 브리지 검출

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [tsv/T06](IP-tsv-T06.md) → V-tsv-T06

**검증 기준선 · gap**

실제 인접선 목록과 단락 모델이 필요하다.

인접 물리 좌표와 그룹 경계쌍을 골라 상보 패턴으로 브리지 모델을 구동한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)
