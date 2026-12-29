# Provide enough power and ground connections

**Micro Architecture Planning** · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md)

`IP-tsv-T25` · [Guide](../guide.md) · [Design status](../../index.html)

Check the current in power vias and the return path under simultaneous activity.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T25)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → IP-tsv-T25 → [V-tsv-T25](V-tsv-T25.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18)

Review the [subsystem test](SS-PKG.md) and [Needs evidence](V-tsv-T25.md) for this requirement.

## 설계 기록 · 전원 TSV 전류와 접지 귀환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → `tsv/T25` → [검증 gap](V-tsv-T25.md)

## 판정할 조건

최악 부하와 허용 결함에서 전원 강하, 귀환 전류, 각 접속부의 전류 밀도가 실제 공정 한계를 넘지 않는다.

## 출처

HBF07.p018.b04.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 18

## 구현 기준선

`unknown` · 신호선 수로 전원·접지 TSV 용량을 추정하지 않는다.

검토본에 확인된 소스 줄이 없다.

## 추적

[시험·증거·보류 사유](V-tsv-T25.md) → [package · 별도 판정](PNR-package.md)
