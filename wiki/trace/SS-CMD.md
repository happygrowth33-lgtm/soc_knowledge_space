# NAND scheduling

`SS-CMD` · [Guide](../guide.md) · [Design status](../../index.html)

Preserve command order and let other planes keep working when one stalls.

SoC requirement · [SOC-03](SOC-03.md)

| Requirement | Review |
| --- | --- |
| [Schedule flash operations without collisions](IP-hbf-nand_cmd.md) | [Needs evidence](V-hbf-nand_cmd.md) |
| [Route commands to the correct core channel](IP-nand-N01.md) | [Passed](V-nand-N01.md) |
| [Hold the command steady while stalled](IP-nand-N02.md) | [Passed](V-nand-N02.md) |
| [Issue commands at the promised rate](IP-nand-N03.md) | [Passed](V-nand-N03.md) |
| [Make progress on writes and erases](IP-nand-N04.md) | [Passed](V-nand-N04.md) |
| [Prevent a second command from claiming a busy plane](IP-nand-N05.md) | [Passed](V-nand-N05.md) |
| [Return each sensing result once](IP-nand-N06.md) | [Passed](V-nand-N06.md) |
| [Hand control from startup to normal operation](IP-nand-N07.md) | [Passed](V-nand-N07.md) |
| [Resume work after the core resets](IP-nand-N08.md) | [Passed](V-nand-N08.md) |
| [Isolate a plane that stops responding](IP-nand-N09.md) | [Needs evidence](V-nand-N09.md) |

## 설계 기록 · NAND 명령 스케줄러

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → SS-CMD

명령의 소유권과 순서를 지키고 정체, 리셋, 무응답에서도 다른 플레인의 진행을 보장한다.

10건 · gap 2 · pass 8

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/nand_cmd](IP-hbf-nand_cmd.md) | NAND 명령과 스케줄링 | full | [gap](V-hbf-nand_cmd.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N01](IP-nand-N01.md) | 두 코어 채널의 명령 분배 | full | [pass](V-nand-N01.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N02](IP-nand-N02.md) | 명령 정체 중 페이로드 유지 | full | [pass](V-nand-N02.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N03](IP-nand-N03.md) | 무정체 명령 발행 간격 | full | [pass](V-nand-N03.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N04](IP-nand-N04.md) | 쓰기·소거 기아 방지 | full | [pass](V-nand-N04.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N05](IP-nand-N05.md) | 플레인 busy 반영 공백 차단 | full | [pass](V-nand-N05.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N06](IP-nand-N06.md) | 센스 보고 역압과 중복 방지 | full | [pass](V-nand-N06.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N07](IP-nand-N07.md) | 부팅 엔진과 일반 경로 소유권 전환 | full | [pass](V-nand-N07.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_boot · accepted](PNR-hbf_boot.md) |
| [nand/N08](IP-nand-N08.md) | 코어 리셋 후 명령 진행 복구 | full | [pass](V-nand-N08.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [media · 별도 판정](PNR-media.md) |
| [nand/N09](IP-nand-N09.md) | 무응답 플레인 격리와 복귀 | partial | [gap](V-nand-N09.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [media · 별도 판정](PNR-media.md) |
