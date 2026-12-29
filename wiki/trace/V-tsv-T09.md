# Test each core die with a loopback

**Micro Architecture Planning** · [MA-TSV-DIAG · Vertical wire diagnostics](../microarchitecture/MA-TSV-DIAG.md)

`V-tsv-T09` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Route a known pattern back from the selected die and verify the returned data and identity.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T09)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [IP-tsv-T09](IP-tsv-T09.md) → V-tsv-T09

## Source and evidence

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [hbf_test.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L33)

Integration test · [Vertical connections](SS-TSV.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 코어 다이 루프백

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [tsv/T09](IP-tsv-T09.md) → V-tsv-T09

**검증 기준선 · gap**

코어 다이 측 루프백 래퍼가 필요하다.

고유 패턴과 의사난수 패턴을 교차 전송하고 송수신 비교기 및 어레이 명령을 동시에 감시한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)
