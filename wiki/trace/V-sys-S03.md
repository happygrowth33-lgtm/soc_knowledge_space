# Keep the rails within their limits during shutdown

**Micro Architecture Planning** · [MA-RAILS · Power sequencing](../microarchitecture/MA-RAILS.md)

`V-sys-S03` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the voltage differences between rails as they fall and verify the shutdown sequence.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S03)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [IP-sys-S03](IP-sys-S03.md) → V-sys-S03

## Source and evidence

[HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85)

Integration test · [Power and reset](SS-POWER.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 전원 레일 관계와 종료 순서

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [sys/S03](IP-sys-S03.md) → V-sys-S03

**검증 기준선 · gap**

정상 전압 관계와 방전 조건의 적용 구간을 공급사와 확정해야 한다.

정상 동작과 과도 구간의 적용 범위를 명확히 정한 뒤 전원 파형의 모든 위반을 검사한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)
