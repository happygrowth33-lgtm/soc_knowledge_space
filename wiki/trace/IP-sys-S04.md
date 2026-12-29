# Isolate the high-voltage monitor pins

**Micro Architecture Planning** · [MA-RAILS · Power sequencing](../microarchitecture/MA-RAILS.md)

`IP-sys-S04` · [Guide](../guide.md) · [Design status](../../index.html)

Verify the pin voltages and isolation while the associated power domains switch on and off.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S04)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → IP-sys-S04 → [V-sys-S04](V-sys-S04.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.21](../../raw/hbf.pdf#page=21)

Review the [subsystem test](SS-POWER.md) and [Needs evidence](V-sys-S04.md) for this requirement.

## 설계 기록 · 고전압 감시 핀과 절연

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → `sys/S04` → [검증 gap](V-sys-S04.md)

## 판정할 조건

Vmon 경로는 12 V 한계를 지키고 베이스 다이는 통과 경로를, 코어 다이는 요구된 ESD 보호를 제공한다.

## 출처

HBF07.p020.t02.r07 · HBF07.p021.b01.s09 · HBF07.p021.b01.s10 · HBF07.p021.b01.s11 · HBF07.p021.b01.s12

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 20, 21

## 구현 기준선

`unknown` · 저전압 디지털 입력과 고전압 통과 배선을 분리해야 한다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S04.md) → [package · 별도 판정](PNR-package.md)
