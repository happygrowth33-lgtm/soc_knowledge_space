# Control how quickly voltage changes

**Micro Architecture Planning** · [MA-RAILS · Power sequencing](../microarchitecture/MA-RAILS.md)

`IP-sys-S02` · [Guide](../guide.md) · [Design status](../../index.html)

Measure the slope of each rail during startup and shutdown at the allowed load extremes.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S02)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → IP-sys-S02 → [V-sys-S02](V-sys-S02.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82)

Review the [subsystem test](SS-POWER.md) and [Needs evidence](V-sys-S02.md) for this requirement.

## 설계 기록 · 전원 상승·하강 기울기

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → `sys/S02` → [검증 gap](V-sys-S02.md)

## 판정할 조건

모든 전원 레일의 상승과 하강이 20 µs/V~20 ms/V 범위이고 램프 시간은 200 ms 미만이다.

## 출처

HBF07.p082.b07.s01 · HBF07.p082.b08.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 82

## 구현 기준선

`unknown` · 실측 파형 및 측정 지점 정의가 없다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S02.md) → [package · 별도 판정](PNR-package.md)
