# Trace each die through assembly

**Micro Architecture Planning** · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md)

`IP-sys-S28` · [Guide](../guide.md) · [Design status](../../index.html)

Record screening results, die identity and assembly stage so a failed stack can be traced to its components.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S28)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → IP-sys-S28 → [V-sys-S28](V-sys-S28.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[HBF 0.7.0 p.17](../../raw/hbf.pdf#page=17)

Review the [subsystem test](SS-PKG.md) and [Needs evidence](V-sys-S28.md) for this requirement.

## 설계 기록 · 다이별 선별과 적층 단계별 추적

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → `sys/S28` → [검증 gap](V-sys-S28.md)

## 판정할 조건

모든 출하 스택에서 각 다이의 로트·위치·리비전과 적층 전후 검사 및 수리 이력을 추적할 수 있다.

## 출처

HBF07.p017.b02.s03

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 17

## 구현 기준선

`unknown` · 적층 전 양품 다이 선별과 조립 후 검사 자료가 필요하다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S28.md) → [package · 별도 판정](PNR-package.md)
