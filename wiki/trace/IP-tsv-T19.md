# Report which repairs the hardware supports

**Micro Architecture Planning** · [MA-TSV-ADMIN · Repair command sequencer](../microarchitecture/MA-TSV-ADMIN.md)

`IP-tsv-T19` · [Guide](../guide.md) · [Design status](../../index.html)

Read HS_REP_CAP and compare the reported capabilities with the implemented repair paths.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T19)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → IP-tsv-T19 → [V-tsv-T19](V-tsv-T19.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30) · [HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100)

Review the [subsystem test](SS-REPAIR.md) and [Needs evidence](V-tsv-T19.md) for this requirement.

## 설계 기록 · HS_REP_CAP 능력 조회

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → `tsv/T19` → [검증 gap](V-tsv-T19.md)

## 판정할 조건

IEEE 1500 명령 0x19로 코어 TSV의 수리 자원 유무를 정확히 조회한다.

## 출처

HBF07.p100.t01.r04 · HBF_TEST.L30.5

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 100

## 구현 기준선

`absent` · 표 32의 길이 TBD는 임의로 고정하지 않았다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T19.md) → [missing · 별도 판정](PNR-missing.md)
