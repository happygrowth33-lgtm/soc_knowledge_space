# Start each power rail in the right order

**Micro Architecture Planning** · [MA-RAILS · Power sequencing](../microarchitecture/MA-RAILS.md)

`V-sys-S01` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Measure the start of every voltage ramp relative to the other rails and reset signals.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S01)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [IP-sys-S01](IP-sys-S01.md) → V-sys-S01

## Source and evidence

[HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82)

Integration test · [Power and reset](SS-POWER.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 전원 인가 순서와 램프 시작

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [sys/S01](IP-sys-S01.md) → V-sys-S01

**검증 기준선 · gap**

논리 준비 신호는 있다. 실제 PMIC 시퀀스가 필요하다.

각 레일의 램프 시작·완료, vdd_ok, reset, READY를 같은 오실로스코프 시간축에 기록한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)
