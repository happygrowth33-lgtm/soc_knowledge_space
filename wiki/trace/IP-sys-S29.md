# Test the worst combined operating conditions

**Micro Architecture Planning** · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md)

`IP-sys-S29` · [Guide](../guide.md) · [Design status](../../index.html)

Measure timing, voltage and temperature together under the most demanding supported workload.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S29)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → IP-sys-S29 → [V-sys-S29](V-sys-S29.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[soc.md L295](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L295) · [soc.md L373](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L373)

Review the [subsystem test](SS-PKG.md) and [Needs evidence](V-sys-S29.md) for this requirement.

## 설계 기록 · 전원·열·타이밍 동시 최악 조건

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → `sys/S29` → [검증 gap](V-sys-S29.md)

## 판정할 조건

두 계산 다이와 네 스택을 동시에 동작시켰을 때 전원 강하·열·타이밍이 모두 승인된 코너 안에 있어야 한다.

## 출처

docs/design/soc.md:295 · docs/design/soc.md:373

## 구현 기준선

`unknown` · 개별 블록 합성과 단독 열 모델만으로는 패키지 조건이 닫히지 않는다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S29.md) → [package · 별도 판정](PNR-package.md)
