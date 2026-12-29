# Enforce the production debug policy

**Micro Architecture Planning** · [MA-ACCESS · Access interlocks](../microarchitecture/MA-ACCESS.md)

`V-sys-S23` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check that a device leaving manufacturing exposes only the debug functions allowed for its lifecycle state.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S23)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [IP-sys-S23](IP-sys-S23.md) → V-sys-S23

## Source and evidence

[HBF 0.7.0 p.88](../../raw/hbf.pdf#page=88) · [HBF 0.7.0 p.124](../../raw/hbf.pdf#page=124)

Integration test · [Test and access control](SS-TEST.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · 출하 후 디버그 권한 전환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [sys/S23](IP-sys-S23.md) → V-sys-S23

**검증 기준선 · gap**

제품별 수명주기 권한 정책이 필요하다.

상태 전환과 리셋 전후에 허가표 전체를 시험하고 승인 및 감사 기록을 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)
