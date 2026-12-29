# Report the result of each repair

**Micro Architecture Planning** · [MA-TSV-ADMIN · Repair command sequencer](../microarchitecture/MA-TSV-ADMIN.md)

`IP-tsv-T21` · [Guide](../guide.md) · [Design status](../../index.html)

Compare SELF_REP_RESULTS with the injected faults and the mapping actually used on the next transfer.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T21)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → IP-tsv-T21 → [V-tsv-T21](V-tsv-T21.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100)

Review the [subsystem test](SS-REPAIR.md) and [Needs evidence](V-tsv-T21.md) for this requirement.

## 설계 기록 · SELF_REP_RESULTS 판독

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → `tsv/T21` → [검증 gap](V-tsv-T21.md)

## 판정할 조건

0x1B 명령으로 직전 수리의 결과를 조회하고 성공·부분 실패·자원 부족을 구별한다.

## 출처

HBF07.p100.t01.r06 · HBF_TEST.L30.5

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 100

## 구현 기준선

`absent` · 결과 길이와 세부 인코딩은 공급사 확정이 필요하다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T21.md) → [missing · 별도 판정](PNR-missing.md)
