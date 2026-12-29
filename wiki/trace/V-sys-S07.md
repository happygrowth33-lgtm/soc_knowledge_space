# Read the boot settings and device identity

**Micro Architecture Planning** · [MA-CLK · Reference and identity capture](../microarchitecture/MA-CLK.md)

`V-sys-S07` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check each strap combination and compare the reported identity with the physical configuration.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S07)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [IP-sys-S07](IP-sys-S07.md) → V-sys-S07

## Source and evidence

[HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.21](../../raw/hbf.pdf#page=21)

Integration test · [Power and reset](SS-POWER.md)

### Physical targets

[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted<br>[package](PNR-package.md) · Separate scope

## 설계 기록 · 기동 스트랩과 장치 식별

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [sys/S07](IP-sys-S07.md) → V-sys-S07

**검증 기준선 · gap**

현 RTL은 스트랩을 읽지만 기동 모드 선택까지 연결하지 않는다.

모든 스트랩 조합과 예약값에서 리셋 전후 샘플과 부팅 경로를 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[hbf_die_aon · accepted](PNR-hbf_die_aon.md) / [package · 별도 판정](PNR-package.md)
