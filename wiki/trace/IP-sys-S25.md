# Use the correct ESD limits for each connection

**Micro Architecture Planning** · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md)

`IP-sys-S25` · [Guide](../guide.md) · [Design status](../../index.html)

Check external pins and connections between dies against the limits for their own package interfaces.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S25)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → IP-sys-S25 → [V-sys-S25](V-sys-S25.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[HBF 0.7.0 p.109](../../raw/hbf.pdf#page=109)

Review the [subsystem test](SS-PKG.md) and [Needs evidence](V-sys-S25.md) for this requirement.

## 설계 기록 · 외부·다이 간 범프 ESD 등급 구분

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → `sys/S25` → [검증 gap](V-sys-S25.md)

## 판정할 조건

표 35에 따라 C2C는 인체모델 1,000 V와 소자대전모델 250 V, D2D는 소자대전모델 30 V의 지정 등급을 만족한다.

## 출처

HBF07.p109.t01.r02 · HBF07.p109.t01.r03 · HBF07.p109.t01.r04

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 109

## 구현 기준선

`unknown` · 여기서 HBM은 인체모델을 뜻한다. 고대역폭 메모리의 수치가 아니다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-sys-S25.md) → [package · 별도 판정](PNR-package.md)
