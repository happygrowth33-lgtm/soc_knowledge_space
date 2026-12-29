# Match the assembled package to the board

**Micro Architecture Planning** · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md)

`IP-sys-S30` · [Guide](../guide.md) · [Design status](../../index.html)

Compare the final pin assignment, orientation and electrical connections with the board design.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S30)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → IP-sys-S30 → [V-sys-S30](V-sys-S30.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[hbf_die.md L162](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L162) · [soc.md L295](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L295)

Review the [subsystem test](SS-PKG.md) and [Needs evidence](V-sys-S30.md) for this requirement.

## 설계 기록 · 조립·보드 연결 최종 일치

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → `sys/S30` → [검증 gap](V-sys-S30.md)

## 판정할 조건

모든 다이의 신호·전원·접지·미연결 핀에 대해 최종 레이아웃과 패키지 및 보드 넷리스트가 일치한다.

## 출처

docs/design/hbf_die.md:162 · docs/design/soc.md:295

## 구현 기준선

`unknown` · 패키지 최종 설계와 보드 검증 보고서가 필요하다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S30.md) → [package · 별도 판정](PNR-package.md)
