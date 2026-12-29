# Estimate how spare wires affect stack yield

**Micro Architecture Planning** · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md)

`IP-tsv-T28` · [Guide](../guide.md) · [Design status](../../index.html)

Compare repair coverage and assembly yield for the proposed spare allocation using measured fault patterns.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T28)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → IP-tsv-T28 → [V-tsv-T28](V-tsv-T28.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[hbf_test.md L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L35)

Review the [subsystem test](SS-PKG.md) and [Needs evidence](V-tsv-T28.md) for this requirement.

## 설계 기록 · 적층 수율과 예비선 정책

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → `tsv/T28` → [검증 gap](V-tsv-T28.md)

## 판정할 조건

측정된 군집 결함 분포를 반영한 적층 후 수리 가능 수율의 하한이 제품 목표를 충족한다.

## 출처

HBF_TEST.L35.1

## 구현 기준선

`unknown` · 독립 결함 가정만으로는 수리 수율을 확정할 수 없다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T28.md) → [package · 별도 판정](PNR-package.md)
