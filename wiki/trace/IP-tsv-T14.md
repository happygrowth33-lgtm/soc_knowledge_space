# Repair independent groups in parallel

**Micro Architecture Planning** · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`IP-tsv-T14` · [Guide](../guide.md) · [Design status](../../index.html)

Inject one fault in each of several groups and check that the repairs leave other groups unchanged.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T14)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → IP-tsv-T14 → [V-tsv-T14](V-tsv-T14.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L35)

Review the [subsystem test](SS-REPAIR.md) and [Needs evidence](V-tsv-T14.md) for this requirement.

## 설계 기록 · 그룹 간 복구 독립성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → `tsv/T14` → [검증 gap](V-tsv-T14.md)

## 판정할 조건

모든 그룹에 각각 한 개의 고장이 있어도 동시에 복구할 수 있고 정상 그룹의 매핑은 바뀌지 않는다.

## 출처

HBF_TEST.L35.1

## 구현 기준선

`absent` · 단일 그룹의 참조 계산만으로 동시 하드웨어 복구는 판단할 수 없다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T14.md) → [missing · 별도 판정](PNR-missing.md)
