# Keep a valid repair map through an interrupted update

**Micro Architecture Planning** · [MA-TSV-REPAIR · Vertical spare selection](../microarchitecture/MA-TSV-REPAIR.md)

`IP-tsv-T17` · [Guide](../guide.md) · [Design status](../../index.html)

Cut power while saving the table. Recover a complete version on the next boot.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T17)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → IP-tsv-T17 → [V-tsv-T17](V-tsv-T17.md)

Physical design · [missing](PNR-missing.md)

## Source and acceptance

[hbf_test.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L30)

Review the [subsystem test](SS-REPAIR.md) and [Needs evidence](V-tsv-T17.md) for this requirement.

## 설계 기록 · 복구 표 갱신의 원자성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-REPAIR](SS-REPAIR.md) → `tsv/T17` → [검증 gap](V-tsv-T17.md)

## 판정할 조건

양단 갱신 도중 리셋·전원 상실이 일어나면 동일 세대로 복귀하거나 채널을 차단한다.

## 출처

HBF_TEST.L30.3

## 구현 기준선

`unknown` · 전원 상실 시의 합의 절차와 맵 오류 검출 규칙이 필요하다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T17.md) → [missing · 별도 판정](PNR-missing.md)
