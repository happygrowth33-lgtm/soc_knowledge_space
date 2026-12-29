# Host reads

`SS-READ` · [Guide](../guide.md) · [Design status](../../index.html)

Preserve response order for each ID and return the correct page data and status after writes.

SoC requirement · [SOC-01](SOC-01.md)

| Requirement | Review |
| --- | --- |
| [Keep each read inside one page](IP-hbf-read_sizes.md) | [Passed](V-hbf-read_sizes.md) |
| [Return reads in order for each ID](IP-hbf-read_order.md) | [Needs evidence](V-hbf-read_order.md) |
| [Let a batch request release waiting reads](IP-hbf-batch.md) | [Needs evidence](V-hbf-batch.md) |
| [Tell the host when read data is safe to use](IP-hbf-read_status.md) | [Blocked](V-hbf-read_status.md) |
| [Read the latest write to an address](IP-hbf-raw.md) | [Needs evidence](V-hbf-raw.md) |

## 설계 기록 · 호스트 읽기

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → SS-READ

페이지 내 읽기 조각과 동일 ID 응답의 순서, 쓰기 뒤 가시성과 상태 코드를 보존한다.

5건 · blocked 1 · gap 3 · pass 1

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/read_sizes](IP-hbf-read_sizes.md) | 64 B 단위의 페이지 내 읽기 | full | [pass](V-hbf-read_sizes.md) | [hbf_rd_port · accepted](PNR-hbf_rd_port.md) |
| [need/read_order](IP-hbf-read_order.md) | 동일 ID의 읽기 응답 순서 | partial | [gap](V-hbf-read_order.md) | [hbf_rd_port · accepted](PNR-hbf_rd_port.md) |
| [need/batch](IP-hbf-batch.md) | 같은 페이지의 읽기 묶음 | partial | [gap](V-hbf-batch.md) | [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md) |
| [need/read_status](IP-hbf-read_status.md) | 읽기 상태 코드와 오류 보고 | full | [blocked](V-hbf-read_status.md) | [hbf_rd_port · accepted](PNR-hbf_rd_port.md) / [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/raw](IP-hbf-raw.md) | 쓰기 후 읽기의 일관성 | partial | [gap](V-hbf-raw.md) | [hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_route · accepted](PNR-hbf_route.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
