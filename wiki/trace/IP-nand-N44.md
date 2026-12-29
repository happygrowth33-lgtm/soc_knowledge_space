# Protect adjacent cells during programming

**Micro Architecture Planning** · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md)

`IP-nand-N44` · [Guide](../guide.md) · [Design status](../../index.html)

Check neighboring pages after a write, a failed program and an interrupted program.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N44)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-nand-N44 → [V-nand-N44](V-nand-N44.md)

Physical design · [media](PNR-media.md)

## Source and acceptance

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Review the [subsystem test](SS-FTL.md) and [Needs evidence](V-nand-N44.md) for this requirement.

## 설계 기록 · 인접 셀 프로그램 교란과 부분 손상

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `nand/N44` → [검증 gap](V-nand-N44.md)

## 판정할 조건

인접 워드라인과 플레인에 반복 기록한 후 피해 페이지의 오류가 승인 한계를 넘지 않아야 한다.

## 출처

HBF07.p106.t01.r02

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 106

## 구현 기준선

`unknown` · 독립 오류만으로는 공간 상관 고장을 판정할 수 없다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-nand-N44.md) → [media · 별도 판정](PNR-media.md)

## 관련 신규 조건

[NAND-LIFE-01](IP-NAND-LIFE-01.md)
