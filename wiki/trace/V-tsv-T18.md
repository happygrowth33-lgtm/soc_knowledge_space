# Meet timing after rerouting a damaged wire

**Micro Architecture Planning** · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`V-tsv-T18` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Measure delay and throughput along the repaired path at the worst supported operating conditions.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T18)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [IP-tsv-T18](IP-tsv-T18.md) → V-tsv-T18

## Source and evidence

[hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34) · [hbf_test.md L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L35)

Integration test · [Lane repair](SS-REPAIR.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 수리 후 처리량과 배선 지연

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [tsv/T18](IP-tsv-T18.md) → V-tsv-T18

**검증 기준선 · gap**

무복구 경로의 성능과 디지털 시뮬레이션 주기는 이 조건을 입증하지 않는다.

복구 전후 7 nm 추정 면적, 추출 지연, 전 채널 유효 데이터량과 오류 수를 같은 부하에서 비교한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)
