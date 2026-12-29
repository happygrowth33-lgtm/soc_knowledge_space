# Stop safely when a group runs out of spares

**Micro Architecture Planning** · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`IP-tsv-T13` · [Guide](../guide.md) · [Design status](../../index.html)

Inject multiple faults into one repair group and check that the device reports the failure before using the damaged path.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T13)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → IP-tsv-T13 → [V-tsv-T13](V-tsv-T13.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L35)

Review the [subsystem test](SS-REPAIR.md) and [Needs evidence](V-tsv-T13.md) for this requirement.

## 설계 기록 · 그룹 내 복수 불량 시 안전 정지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → `tsv/T13` → [검증 gap](V-tsv-T13.md)

## 판정할 조건

한 그룹의 가용 예비 수를 넘기면 복구 불가를 명시하고 대상 채널을 fatal로 격리한다.

## 출처

HBF_TEST.L35.1

## 구현 기준선

`absent` · 일반적인 fatal 신호만으로 TSV 복구 불가 처리를 인정하지 않는다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T13.md) → [missing · 별도 판정](PNR-missing.md)
