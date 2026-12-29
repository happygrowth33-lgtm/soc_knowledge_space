# Control how quickly voltage changes

**Micro Architecture Planning** · [MA-RAILS · Power sequencing](../microarchitecture/MA-RAILS.md)

`V-sys-S02` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Measure the slope of each rail during startup and shutdown at the allowed load extremes.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S02)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [IP-sys-S02](IP-sys-S02.md) → V-sys-S02

## Source and evidence

[HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82)

Integration test · [Power and reset](SS-POWER.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 전원 상승·하강 기울기

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [sys/S02](IP-sys-S02.md) → V-sys-S02

**검증 기준선 · gap**

실측 파형 및 측정 지점 정의가 없다.

최소·최대 부하와 냉간·고온 조건에서 레일별 양방향 경계값을 추출한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)
