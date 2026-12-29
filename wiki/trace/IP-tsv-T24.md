# Meet the vertical link timing and noise limits

**Micro Architecture Planning** · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md)

`IP-tsv-T24` · [Guide](../guide.md) · [Design status](../../index.html)

Measure delay, crosstalk and skew on the extracted stack interconnect across operating corners.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T24)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → IP-tsv-T24 → [V-tsv-T24](V-tsv-T24.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34)

Review the [subsystem test](SS-PKG.md) and [Needs evidence](V-tsv-T24.md) for this requirement.

## 설계 기록 · TSV 지연·누화·스큐 예산

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → `tsv/T24` → [검증 gap](V-tsv-T24.md)

## 판정할 조건

최악 적층 RC 및 동시 전환 조건에서 설정·유지 시간과 잡음 여유가 승인 한계를 만족해야 한다.

## 출처

HBF_TEST.L34.1

## 구현 기준선

`unknown` · 공정·패키지 기생 모델과 승인 마진이 필요하다.

- [rtl/hbf/hbf_die_pins.sv L5](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L5)

## 추적

[시험·증거·보류 사유](V-tsv-T24.md) → [package · 별도 판정](PNR-package.md)
