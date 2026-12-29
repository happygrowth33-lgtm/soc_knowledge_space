# Protect power bumps at the package boundary

**Micro Architecture Planning** · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md)

`IP-sys-S26` · [Guide](../guide.md) · [Design status](../../index.html)

Confirm that the external protection network covers each required power path.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S26)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → IP-sys-S26 → [V-sys-S26](V-sys-S26.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[HBF 0.7.0 p.109](../../raw/hbf.pdf#page=109)

Review the [subsystem test](SS-PKG.md) and [Needs evidence](V-sys-S26.md) for this requirement.

## 설계 기록 · 전원 범프의 외부 보호

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → `sys/S26` → [검증 gap](V-sys-S26.md)

## 판정할 조건

제품 사양이 요구하는 전원 범프용 외부 보호 다이오드가 PCB 또는 인터포저에 연결돼야 한다.

## 출처

HBF07.p109.b01.s01 · HBF07.p109.b01.s05

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 109

## 구현 기준선

`unknown` · TSV 보호 다이오드와 수직 신호선 예비 매핑은 별개다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S26.md) → [package · 별도 판정](PNR-package.md)
