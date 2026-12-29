# Host writes

`SS-WRITE` · [Guide](../guide.md) · [Design status](../../index.html)

Assemble 4 KiB pages and wait for a final result before acknowledging each write.

SoC requirement · [SOC-01](SOC-01.md)

| Requirement | Review |
| --- | --- |
| [Build a full page from smaller writes](IP-hbf-write_sizes.md) | [Needs evidence](V-hbf-write_sizes.md) |
| [Handle an incomplete page write](IP-hbf-collect.md) | [Passed](V-hbf-collect.md) |
| [Limit the number of unfinished writes](IP-hbf-pending.md) | [Needs evidence](V-hbf-pending.md) |
| [Write the pages of a block in sequence](IP-hbf-write_order.md) | [Needs evidence](V-hbf-write_order.md) |
| [Recover from a failed page program](IP-hbf-program_fail.md) | [Passed](V-hbf-program_fail.md) |
| [Acknowledge a write only when it finishes](IP-hbf-write_answer.md) | [Needs evidence](V-hbf-write_answer.md) |

## 설계 기록 · 호스트 쓰기

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → SS-WRITE

조각을 4 KiB로 조립하고 완료가 확정된 뒤 응답한다. 실패 범위와 시간 제한을 확인한다.

6건 · gap 4 · pass 2

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/write_sizes](IP-hbf-write_sizes.md) | 64 B 조각을 모아 4 KiB 쓰기 | partial | [gap](V-hbf-write_sizes.md) | [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) |
| [need/collect](IP-hbf-collect.md) | 쓰기 조각 수집과 시간 제한 | full | [pass](V-hbf-collect.md) | [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) |
| [need/pending](IP-hbf-pending.md) | 보류할 수 있는 쓰기 수 | full | [gap](V-hbf-pending.md) | [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) |
| [need/write_order](IP-hbf-write_order.md) | 블록 내 페이지 쓰기 순서 | partial | [gap](V-hbf-write_order.md) | [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_blk · accepted](PNR-hbf_blk.md) |
| [need/program_fail](IP-hbf-program_fail.md) | 프로그램 실패 후 복구 | full | [pass](V-hbf-program_fail.md) | [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_blk · accepted](PNR-hbf_blk.md) |
| [need/write_answer](IP-hbf-write_answer.md) | 플래시 저장 후 쓰기 응답 | full | [gap](V-hbf-write_answer.md) | [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) |
