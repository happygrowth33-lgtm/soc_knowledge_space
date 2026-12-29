# Keep the rails within their limits during shutdown

**Micro Architecture Planning** · [MA-RAILS · Power sequencing](../microarchitecture/MA-RAILS.md)

`IP-sys-S03` · [Guide](../guide.md) · [Design status](../../index.html)

Check the voltage differences between rails as they fall and verify the shutdown sequence.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S03)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → IP-sys-S03 → [V-sys-S03](V-sys-S03.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85)

Review the [subsystem test](SS-POWER.md) and [Needs evidence](V-sys-S03.md) for this requirement.

## 설계 기록 · 전원 레일 관계와 종료 순서

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → `sys/S03` → [검증 gap](V-sys-S03.md)

## 판정할 조건

구간별 전압 관계를 승인된 시퀀스와 대조한다. VCCE 하강 시 VPPH·VPPL은 완전 방전까지 VCCE보다 낮아야 한다.

## 출처

HBF07.p082.b03.s01 · HBF07.p082.b04.s01 · HBF07.p082.b06.s01 · HBF07.p085.b01.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 82, 85

## 구현 기준선

`unknown` · 정상 전압 관계와 방전 조건의 적용 구간을 공급사와 확정해야 한다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S03.md) → [package · 별도 판정](PNR-package.md)
