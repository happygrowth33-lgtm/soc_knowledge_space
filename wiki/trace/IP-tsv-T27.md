# Keep connections intact through thermal cycling

**Micro Architecture Planning** · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md)

`IP-tsv-T27` · [Guide](../guide.md) · [Design status](../../index.html)

Measure continuity and resistance before and after temperature cycling.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T27)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → IP-tsv-T27 → [V-tsv-T27](V-tsv-T27.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Review the [subsystem test](SS-PKG.md) and [Needs evidence](V-tsv-T27.md) for this requirement.

## 설계 기록 · 열 사이클 후 접속 신뢰성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → `tsv/T27` → [검증 gap](V-tsv-T27.md)

## 판정할 조건

승인된 열·습도·수명 스트레스 후 층별 저항 변화와 신규 결함 수가 승인 한계 안이어야 한다.

## 출처

HBF07.p106.t01.r02

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 106

## 구현 기준선

`unknown` · 노화로 인한 신규 고장과 출하 시 불량을 분리할 필요가 있다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T27.md) → [package · 별도 판정](PNR-package.md)
