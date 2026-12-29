# Test and access control

`SS-TEST` · [Guide](../guide.md) · [Design status](../../index.html)

Check permissions for debug, tests and updates. Prevent conflicting operations.

SoC requirement · [SOC-06](SOC-06.md)

| Requirement | Review |
| --- | --- |
| [Run a built-in memory test](IP-hbf-admin_bist.md) | [Deferred](V-hbf-admin_bist.md) |
| [Control access to the manufacturing test ports](IP-hbf-test_ports.md) | [Deferred](V-hbf-test_ports.md) |
| [Update device firmware safely](IP-hbf-firmware.md) | [Deferred](V-hbf-firmware.md) |
| [Apply the selected data protection features](IP-hbf-security.md) | [Deferred](V-hbf-security.md) |
| [Select one channel through the IEEE 1500 port](IP-sys-S15.md) | [Needs evidence](V-sys-S15.md) |
| [Keep direct access locked](IP-sys-S16.md) | [Passed](V-sys-S16.md) |
| [Block alternate paths when direct access is off](IP-sys-S17.md) | [Needs evidence](V-sys-S17.md) |
| [Prevent a destructive self-test during normal use](IP-sys-S18.md) | [Needs evidence](V-sys-S18.md) |
| [Limit a write test to its selected range](IP-sys-S19.md) | [Needs evidence](V-sys-S19.md) |
| [Run a read-only health check](IP-sys-S20.md) | [Needs evidence](V-sys-S20.md) |
| [Recover from a self-test that stops responding](IP-sys-S21.md) | [Needs evidence](V-sys-S21.md) |
| [Activate only a verified firmware image](IP-sys-S22.md) | [Needs evidence](V-sys-S22.md) |
| [Enforce the production debug policy](IP-sys-S23.md) | [Needs evidence](V-sys-S23.md) |
| [Protect model data when power is removed](IP-sys-S24.md) | [Needs evidence](V-sys-S24.md) |

## 설계 기록 · 자가시험과 접근 제어

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → SS-TEST

시험·디버그·업데이트 권한을 검증하고 비인가 접근과 파괴적 동시 실행을 막는다.

14건 · deferred 4 · gap 9 · pass 1

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/admin_bist](IP-hbf-admin_bist.md) | 내장 자가 시험 | deferred | [deferred](V-hbf-admin_bist.md) | [optional · 별도 판정](PNR-optional.md) |
| [need/test_ports](IP-hbf-test_ports.md) | IEEE 1500과 직접 접근 시험 포트 | deferred | [deferred](V-hbf-test_ports.md) | [optional · 별도 판정](PNR-optional.md) |
| [need/firmware](IP-hbf-firmware.md) | 펌웨어 다운로드 | deferred | [deferred](V-hbf-firmware.md) | [optional · 별도 판정](PNR-optional.md) |
| [need/security](IP-hbf-security.md) | 암호화와 기동 시 소거 | deferred | [deferred](V-hbf-security.md) | [optional · 별도 판정](PNR-optional.md) |
| [sys/S15](IP-sys-S15.md) | IEEE 1500 명령 선택과 채널 격리 | absent | [gap](V-sys-S15.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S16](IP-sys-S16.md) | DA 접근 잠금 유지 | full | [pass](V-sys-S16.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S17](IP-sys-S17.md) | DA 비활성 조건에서 우회 접근 차단 | partial | [gap](V-sys-S17.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S18](IP-sys-S18.md) | 파괴성 자가시험의 실행 승인과 배타성 | absent | [gap](V-sys-S18.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S19](IP-sys-S19.md) | 범위 지정 기록·판독 자가시험 | absent | [gap](V-sys-S19.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S20](IP-sys-S20.md) | 비파괴 읽기 상태 검사 | absent | [gap](V-sys-S20.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S21](IP-sys-S21.md) | 자가시험 무응답 복구 | absent | [gap](V-sys-S21.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S22](IP-sys-S22.md) | 검증되지 않은 펌웨어의 활성화 방지 | absent | [gap](V-sys-S22.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S23](IP-sys-S23.md) | 출하 후 디버그 권한 전환 | unknown | [gap](V-sys-S23.md) | [missing · 별도 판정](PNR-missing.md) |
| [sys/S24](IP-sys-S24.md) | 전원 차단 후 모델 데이터 보호 | unknown | [gap](V-sys-S24.md) | [missing · 별도 판정](PNR-missing.md) |
