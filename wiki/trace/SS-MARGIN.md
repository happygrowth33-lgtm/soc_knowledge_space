# Read recovery

`SS-MARGIN` · [Guide](../guide.md) · [Design status](../../index.html)

Verify the stored layout, correction limits and the version returned after a retry.

SoC requirement · [SOC-08](SOC-08.md)

| Requirement | Review |
| --- | --- |
| [Make room for error correction](IP-NAND-ECC-01.md) | [Test planned](V-NAND-ECC-01.md) |
| [Compare BCH and LDPC on the same errors](IP-NAND-ECC-02.md) | [If selected](V-NAND-ECC-02.md) |
| [Keep retries on the same page version](IP-NAND-ECC-03.md) | [Blocked](V-NAND-ECC-03.md) |
| [Tell firmware what to do after a read error](IP-NAND-ECC-04.md) | [Test planned](V-NAND-ECC-04.md) |

## 설계 기록 · 저장 형식과 판독 복구

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → SS-MARGIN

코드워드 배치부터 재시도·세대 충돌까지 데이터 반환과 오류 보고를 대조한다.

4건 · 시험 예정 2 · 조건부 1 · 차단 1

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [NAND-ECC-01](IP-NAND-ECC-01.md) | BCH 저장 공간 경계 | unassessed | [시험 예정](V-NAND-ECC-01.md) | [hbf_ecc_dec · not_run](PNR-hbf_ecc_dec.md) / [hbf_dat · not_run](PNR-hbf_dat.md) / [media · external](PNR-media.md) |
| [NAND-ECC-02](IP-NAND-ECC-02.md) | BCH와 LDPC 선택 평가 | unassessed | [조건부](V-NAND-ECC-02.md) | [hbf_ecc_dec · not_run](PNR-hbf_ecc_dec.md) / [missing · unallocated](PNR-missing.md) |
| [NAND-ECC-03](IP-NAND-ECC-03.md) | 적응형 읽기와 매핑 세대 | unassessed | [차단](V-NAND-ECC-03.md) | [hbf_rd_dir · not_run](PNR-hbf_rd_dir.md) / [hbf_wr_dir · not_run](PNR-hbf_wr_dir.md) / [hbf_dat · not_run](PNR-hbf_dat.md) |
| [NAND-ECC-04](IP-NAND-ECC-04.md) | 오류 경계와 FW 반환 | unassessed | [시험 예정](V-NAND-ECC-04.md) | [hbf_rd_port · not_run](PNR-hbf_rd_port.md) / [hbf_mgt · not_run](PNR-hbf_mgt.md) / [software · not_applicable](PNR-software.md) |
