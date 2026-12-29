# Report which repairs the hardware supports

**Micro Architecture Planning** · [MA-TSV-ADMIN · Repair command sequencer](../microarchitecture/MA-TSV-ADMIN.md)

`V-tsv-T19` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Read HS_REP_CAP and compare the reported capabilities with the implemented repair paths.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T19)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [IP-tsv-T19](IP-tsv-T19.md) → V-tsv-T19

## Source and evidence

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100)

Integration test · [Lane repair](SS-REPAIR.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · HS_REP_CAP 능력 조회

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → [tsv/T19](IP-tsv-T19.md) → V-tsv-T19

**검증 기준선 · gap**

표 32의 길이 TBD는 임의로 고정하지 않았다.

정상·자원 없음·소진 상태에서 문서화한 필드와 하드웨어 결과를 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)
