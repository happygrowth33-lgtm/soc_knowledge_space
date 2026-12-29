# Repair independent groups in parallel

**Micro Architecture Planning** · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`V-tsv-T14` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Inject one fault in each of several groups and check that the repairs leave other groups unchanged.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T14)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [IP-tsv-T14](IP-tsv-T14.md) → V-tsv-T14

## Source and evidence

[hbf_test.md L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L35)

Integration test · [Lane repair](SS-REPAIR.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 그룹 간 복구 독립성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [tsv/T14](IP-tsv-T14.md) → V-tsv-T14

**검증 기준선 · gap**

단일 그룹의 참조 계산만으로 동시 하드웨어 복구는 판단할 수 없다.

방향·채널·그룹을 교차한 다중 결함표와 최종 선번표를 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)
