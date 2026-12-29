# Retain data at high temperature

**Micro Architecture Planning** · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md)

`IP-nand-N40` · [Guide](../guide.md) · [Design status](../../index.html)

Measure retention on powered devices at the specified temperature and wear level.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N40)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-nand-N40 → [V-nand-N40](V-nand-N40.md)

Physical design · [media](PNR-media.md)

## Source and acceptance

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Review the [subsystem test](SS-FTL.md) and [Needs evidence](V-nand-N40.md) for this requirement.

## 설계 기록 · 고온 대기 중 데이터 보존

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `nand/N40` → [검증 gap](V-nand-N40.md)

## 판정할 조건

전원 인가 상태 85°C에서 24시간 보존 후 규정 데이터를 복구하고 오류 기준을 충족한다.

## 출처

HBF07.p106.b01.s04 · HBF07.p106.t01.r02

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 106

## 관련 설계 노트

- [공개 NAND의 기하 구조와 HBF 모델의 경계](../nand.md) · ONFI p. 107, 121, 124 / SLC p. 1, 17, 18, 19, 34

## 구현 기준선

`unknown` · 코어 다이 보존 인증 결과가 필요하다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-nand-N40.md) → [media · 별도 판정](PNR-media.md)

## 관련 신규 조건

[NAND-LIFE-01](IP-NAND-LIFE-01.md)
