# Product qualification

`SS-QUAL` · [Guide](../guide.md) · [Design status](../../index.html)

Check manufacturing records and isolate delayed responses and partial failures.

SoC requirement · [SOC-06](SOC-06.md)

| Requirement | Review |
| --- | --- |
| [Resolve pending DMA transfers after link loss](IP-sys-S31.md) | [Needs evidence](V-sys-S31.md) |
| [Keep late responses away from reused IDs](IP-sys-S32.md) | [Needs evidence](V-sys-S32.md) |
| [Reuse group numbers only after a step ends](IP-sys-S33.md) | [Needs evidence](V-sys-S33.md) |
| [Isolate a failed stack](IP-sys-S34.md) | [Needs evidence](V-sys-S34.md) |
| [Carry errors back from all 64 channels](IP-sys-S35.md) | [Needs evidence](V-sys-S35.md) |
| [Keep every workload moving under mixed traffic](IP-sys-S36.md) | [Needs evidence](V-sys-S36.md) |
| [Check every clock and reset crossing](IP-sys-S37.md) | [Needs evidence](V-sys-S37.md) |
| [Identify incompatible hardware revisions](IP-sys-S38.md) | [Needs evidence](V-sys-S38.md) |

## 설계 기록 · 출하 조건과 장애 격리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → SS-QUAL

신뢰성과 제조 이력을 확인하고 전체 시스템에서 늦은 응답과 부분 고장을 격리한다.

8건 · gap 8

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [sys/S31](IP-sys-S31.md) | 미완료 DMA와 링크 단절의 원자성 | partial | [gap](V-sys-S31.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S32](IP-sys-S32.md) | 늦은 응답과 재사용 ID 분리 | partial | [gap](V-sys-S32.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S33](IP-sys-S33.md) | 스텝 경계의 그룹 번호 재사용 | partial | [gap](V-sys-S33.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S34](IP-sys-S34.md) | 한 스택의 장애 격리와 부분 운전 | partial | [gap](V-sys-S34.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S35](IP-sys-S35.md) | 64개 채널 전체의 데이터 오류 전파 | partial | [gap](V-sys-S35.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S36](IP-sys-S36.md) | 혼합 부하 QoS와 장시간 진행 | partial | [gap](V-sys-S36.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S37](IP-sys-S37.md) | 클록·리셋 도메인 경계 전수 점검 | partial | [gap](V-sys-S37.md) | [system · 별도 판정](PNR-system.md) |
| [sys/S38](IP-sys-S38.md) | 생산 리비전 혼합과 인터페이스 식별 | unknown | [gap](V-sys-S38.md) | [system · 별도 판정](PNR-system.md) |
