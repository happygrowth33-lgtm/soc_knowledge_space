# Block alternate paths when direct access is off

**Micro Architecture Planning** · [MA-ACCESS · Access interlocks](../microarchitecture/MA-ACCESS.md)

`V-sys-S17` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Exercise all documented control paths and verify that a disabled test port remains inaccessible.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S17)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [IP-sys-S17](IP-sys-S17.md) → V-sys-S17

## Source and evidence

[HBF 0.7.0 p.88](../../raw/hbf.pdf#page=88)

Integration test · [Test and access control](SS-TEST.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · DA 비활성 조건에서 우회 접근 차단

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [sys/S17](IP-sys-S17.md) → V-sys-S17

**검증 기준선 · gap**

DA 미지원 방침을 실제 패드 연결과 함께 검증해야 한다.

지원 여부와 핀 종단을 확인하고 기동·리셋·정상 모드별 진입 시도와 외부 신호를 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)
