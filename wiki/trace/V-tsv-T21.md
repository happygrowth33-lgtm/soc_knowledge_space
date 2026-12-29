# Report the result of each repair

**Micro Architecture Planning** · [MA-TSV-ADMIN · Repair command sequencer](../microarchitecture/MA-TSV-ADMIN.md)

`V-tsv-T21` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare SELF_REP_RESULTS with the injected faults and the mapping actually used on the next transfer.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T21)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [IP-tsv-T21](IP-tsv-T21.md) → V-tsv-T21

## Source and evidence

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100)

Integration test · [Lane repair](SS-REPAIR.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · SELF_REP_RESULTS 판독

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [tsv/T21](IP-tsv-T21.md) → V-tsv-T21

**검증 기준선 · gap**

결과 길이와 세부 인코딩은 공급사 확정이 필요하다.

서로 다른 두 번의 수리를 수행하고 새 결과와 이전 결과의 혼선을 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)
