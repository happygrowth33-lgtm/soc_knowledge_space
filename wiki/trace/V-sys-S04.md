# Isolate the high-voltage monitor pins

**Micro Architecture Planning** · [MA-RAILS · Power sequencing](../microarchitecture/MA-RAILS.md)

`V-sys-S04` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Verify the pin voltages and isolation while the associated power domains switch on and off.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S04)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [IP-sys-S04](IP-sys-S04.md) → V-sys-S04

## Source and evidence

[HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.21](../../raw/hbf.pdf#page=21)

Integration test · [Power and reset](SS-POWER.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 고전압 감시 핀과 절연

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [sys/S04](IP-sys-S04.md) → V-sys-S04

**검증 기준선 · gap**

저전압 디지털 입력과 고전압 통과 배선을 분리해야 한다.

VPGM·VERA 최대 파형과 비인가 상태 역급전, 절연 및 클램프 정격을 소자 모델과 실측으로 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)
