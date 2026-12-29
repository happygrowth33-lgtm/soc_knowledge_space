# Support reliability estimates with measurements

**Micro Architecture Planning** · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md)

`IP-sys-S27` · [Guide](../guide.md) · [Design status](../../index.html)

Trace the failure-rate estimates to sample size, operating conditions and measured device life.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S27)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → IP-sys-S27 → [V-sys-S27](V-sys-S27.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Review the [subsystem test](SS-PKG.md) and [Needs evidence](V-sys-S27.md) for this requirement.

## 설계 기록 · MTBF와 연간 고장률 근거

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → `sys/S27` → [검증 gap](V-sys-S27.md)

## 판정할 조건

표 33의 MTBF 2천만 시간과 AFR 0.04%에 대해 각 지표의 정의·반올림·관측 환경과 신뢰 한계를 문서화하여 충족을 입증한다.

## 출처

HBF07.p106.t01.r02

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 106

## 구현 기준선

`unknown` · 양산 신뢰성 자료와 구체적인 수락 통계가 필요하다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S27.md) → [package · 별도 판정](PNR-package.md)
