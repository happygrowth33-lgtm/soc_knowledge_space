# Block management

`SS-FTL` · [Guide](../guide.md) · [Design status](../../index.html)

Replace bad blocks, track wear and refresh pages before the data becomes unreliable.

SoC requirement · [SOC-03](SOC-03.md)

| Requirement | Review |
| --- | --- |
| [Warn when a block exceeds its read limit](IP-hbf-read_count.md) | [Passed](V-hbf-read_count.md) |
| [Replace bad blocks and report any loss of capacity](IP-hbf-bad_blocks.md) | [Needs evidence](V-hbf-bad_blocks.md) |
| [Remember which blocks have retired](IP-hbf-reduced.md) | [Needs evidence](V-hbf-reduced.md) |
| [Spread erase cycles across blocks](IP-hbf-wear.md) | [Needs evidence](V-hbf-wear.md) |
| [Swap zones without mixing up their data](IP-hbf-zones.md) | [Passed](V-hbf-zones.md) |
| [Replace a failed block and handle the last spare](IP-nand-N35.md) | [Passed](V-nand-N35.md) |
| [Warn when only one spare block remains](IP-nand-N36.md) | [Needs evidence](V-nand-N36.md) |
| [Change the wear-leveling policy safely](IP-nand-N37.md) | [Passed](V-nand-N37.md) |
| [Report erase counts and lifetime limits](IP-nand-N38.md) | [Passed](V-nand-N38.md) |
| [Refresh a block before repeated reads damage it](IP-nand-N39.md) | [Passed](V-nand-N39.md) |
| [Refresh data before it becomes unreliable](IP-hbf-refresh.md) | [Needs evidence](V-hbf-refresh.md) |
| [Limit the impact of a failed program operation](IP-nand-N34.md) | [Passed](V-nand-N34.md) |
| [Retain data at high temperature](IP-nand-N40.md) | [Needs evidence](V-nand-N40.md) |
| [Publish the retention limit after power loss](IP-nand-N41.md) | [Needs evidence](V-nand-N41.md) |
| [Allow enough time to recover from read disturb](IP-nand-N43.md) | [Needs evidence](V-nand-N43.md) |
| [Protect adjacent cells during programming](IP-nand-N44.md) | [Needs evidence](V-nand-N44.md) |
| [Notify the host as the device wears out](IP-nand-N42.md) | [Needs evidence](V-nand-N42.md) |

## 설계 기록 · 블록 관리와 수명

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → SS-FTL

불량 블록을 교체하고 마모, 읽기 교란, 데이터 보존과 수명 경보를 관리한다.

17건 · gap 10 · pass 7

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/read_count](IP-hbf-read_count.md) | 블록별 읽기 횟수와 경고 | full | [pass](V-hbf-read_count.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/bad_blocks](IP-hbf-bad_blocks.md) | 불량 블록 교체와 퇴역 | full | [gap](V-hbf-bad_blocks.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/reduced](IP-hbf-reduced.md) | 퇴역 블록 지도 유지 | full | [gap](V-hbf-reduced.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/wear](IP-hbf-wear.md) | 마모 평준화 | full | [gap](V-hbf-wear.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/zones](IP-hbf-zones.md) | 영역 교환과 소거 횟수 | full | [pass](V-hbf-zones.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [nand/N35](IP-nand-N35.md) | 불량 블록 교체와 예비 소진 | full | [pass](V-nand-N35.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [nand/N36](IP-nand-N36.md) | 마지막 예비 블록 경보 | partial | [gap](V-nand-N36.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [nand/N37](IP-nand-N37.md) | 마모 분산 모드 전환 | full | [pass](V-nand-N37.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [nand/N38](IP-nand-N38.md) | 한계 및 평균 P/E 횟수 조회 | full | [pass](V-nand-N38.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [nand/N39](IP-nand-N39.md) | 리프레시용 물리 블록 읽기 횟수 | full | [pass](V-nand-N39.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/refresh](IP-hbf-refresh.md) | 보존을 위한 데이터 재기록 | full | [gap](V-hbf-refresh.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N34](IP-nand-N34.md) | 프로그램 실패의 오류 범위 | full | [pass](V-nand-N34.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N40](IP-nand-N40.md) | 고온 대기 중 데이터 보존 | unknown | [gap](V-nand-N40.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N41](IP-nand-N41.md) | 전원 차단 후 보존 한계 고지 | partial | [gap](V-nand-N41.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N43](IP-nand-N43.md) | 읽기 교란 한계와 리프레시 여유 | partial | [gap](V-nand-N43.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N44](IP-nand-N44.md) | 인접 셀 프로그램 교란과 부분 손상 | unknown | [gap](V-nand-N44.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N42](IP-nand-N42.md) | 수명 종료와 호스트 경보 정책 | partial | [gap](V-nand-N42.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [system · 별도 판정](PNR-system.md) |
