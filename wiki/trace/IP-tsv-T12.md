# Apply the same repair at both ends

**Micro Architecture Planning** · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`IP-tsv-T12` · [Guide](../guide.md) · [Design status](../../index.html)

Compare the shift mapping on both dies and repeat the data test after repair.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T12)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → IP-tsv-T12 → [V-tsv-T12](V-tsv-T12.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30)

Review the [subsystem test](SS-REPAIR.md) and [Needs evidence](V-tsv-T12.md) for this requirement.

## 설계 기록 · 시프트 복구의 양단 일치

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → `tsv/T12` → [검증 gap](V-tsv-T12.md)

## 판정할 조건

결함 전의 선은 제자리를 사용하고 이후부터 하나씩 이동한다. 양단 복원 결과가 모든 비트에서 같아야 한다.

## 출처

HBF_TEST.L30.2

## 구현 기준선

`absent` · 수신 역변환과 송신 선택기 모두 필요하다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T12.md) → [missing · 별도 판정](PNR-missing.md)
