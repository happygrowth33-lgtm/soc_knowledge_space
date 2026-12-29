# Error correction and retry

`SS-ECC` · [Guide](../guide.md) · [Design status](../../index.html)

Keep the same page version when changing the read voltage. Report warnings and failures accurately.

SoC requirement · [SOC-03](SOC-03.md)

| Requirement | Review |
| --- | --- |
| [Correct recoverable errors and report lost data](IP-hbf-ecc.md) | [Blocked](V-hbf-ecc.md) |
| [Find the limit of error correction](IP-nand-N28.md) | [Passed](V-nand-N28.md) |
| [Warn when a read needs substantial correction](IP-nand-N31.md) | [Passed](V-nand-N31.md) |
| [Retry a read at a different voltage](IP-hbf-retry.md) | [Needs evidence](V-hbf-retry.md) |
| [Coordinate retries between the host and device](IP-nand-N29.md) | [Passed](V-nand-N29.md) |
| [Read the right copy when a page moves](IP-nand-N30.md) | [Blocked](V-nand-N30.md) |
| [Measure how wear and heat affect cell errors](IP-nand-N32.md) | [Needs evidence](V-nand-N32.md) |
| [Measure errors that remain after correction](IP-nand-N33.md) | [Needs evidence](V-nand-N33.md) |

## 설계 기록 · 오류 정정과 읽기 재시도

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → SS-ECC

읽기 전압을 바꿔도 같은 페이지 세대를 유지하고 실패와 경고를 정확하게 전달한다.

8건 · blocked 2 · gap 3 · pass 3

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/ecc](IP-hbf-ecc.md) | 오류 정정과 비트 손실률 | full | [blocked](V-hbf-ecc.md) | [hbf_ecc_dec · accepted](PNR-hbf_ecc_dec.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N28](IP-nand-N28.md) | 코드워드의 오류 정정 경계 | full | [pass](V-nand-N28.md) | [hbf_ecc_dec · accepted](PNR-hbf_ecc_dec.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N31](IP-nand-N31.md) | 고정정 워드 경고와 데이터 유효성 | full | [pass](V-nand-N31.md) | [hbf_ecc_dec · accepted](PNR-hbf_ecc_dec.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [need/retry](IP-hbf-retry.md) | 읽기 전압을 바꿔 재시도 | partial | [gap](V-hbf-retry.md) | [hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md) |
| [nand/N29](IP-nand-N29.md) | 호스트·자동 판독 재시도 | full | [pass](V-nand-N29.md) | [hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md) |
| [nand/N30](IP-nand-N30.md) | 매핑 변경 중 재시도 데이터 일관성 | partial | [blocked · 관찰](V-nand-N30.md) | [hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N32](IP-nand-N32.md) | 수명·온도별 원시 셀 오류 분포 | unknown | [gap](V-nand-N32.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N33](IP-nand-N33.md) | 정정 후 비트 오류율 한계 | unknown | [gap](V-nand-N33.md) | [media · 별도 판정](PNR-media.md) |
