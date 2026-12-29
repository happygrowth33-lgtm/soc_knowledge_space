# Start and operate the device safely

`SOC-06` · [Guide](../guide.md) · [Design status](../../index.html)

Check startup, shutdown, temperature limits and access rules. Isolate failures and define the tests each unit needs before shipment.

Architecture goal · [ARD-06](ARD-06.md)

| Subsystem | What it must do |
| --- | --- |
| [Device management](SS-MGMT.md) | Expose settings, errors, interrupts and management commands to firmware. |
| [Power and reset](SS-POWER.md) | Wait for stable power and clocks before startup. Preserve data across shutdown and reset. |
| [Thermal control](SS-THERM.md) | Respond to heat and sensor failures by throttling traffic, raising an alarm or shutting down safely. |
| [Test and access control](SS-TEST.md) | Check permissions for debug, tests and updates. Prevent conflicting operations. |
| [Product qualification](SS-QUAL.md) | Check manufacturing records and isolate delayed responses and partial failures. |

## 설계 기록 · 기동, 운영, 시험과 출하

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → SOC-06

리셋·전원·온도·관리 경로의 상태 전이를 검증하고 자가시험, 접근 제어, 출하 선별과 장애 격리 조건을 확정한다.

미채택 기능의 범위 승인, PVT·ESD·열 실측과 생산 추적 자료가 필요하다.

## 하위 검증 기준선

50건 · blocked 2 · deferred 4 · gap 36 · pass 8

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [관리와 레지스터](SS-MGMT.md) | 관리 명령, 설정, 오류 로그, 인터럽트와 사이드밴드의 가시성을 검증한다. | 8 |
| [전원·리셋](SS-POWER.md) | 전원 레일과 기준 클록의 조건을 만족한 뒤 기동하고 리셋 또는 종료 때 데이터를 보존한다. | 11 |
| [온도 제어](SS-THERM.md) | 온도와 센서 오류에 따라 전송량을 제한하고 과열을 알리거나 안전하게 종료한다. | 9 |
| [자가시험과 접근 제어](SS-TEST.md) | 시험·디버그·업데이트 권한을 검증하고 비인가 접근과 파괴적 동시 실행을 막는다. | 14 |
| [출하 조건과 장애 격리](SS-QUAL.md) | 신뢰성과 제조 이력을 확인하고 전체 시스템에서 늦은 응답과 부분 고장을 격리한다. | 8 |
