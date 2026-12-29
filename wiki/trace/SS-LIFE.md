# Device lifetime

`SS-LIFE` · [Guide](../guide.md) · [Design status](../../index.html)

Measure the effects of wear, heat, read disturb and power loss. Check the warnings firmware receives.

SoC requirement · [SOC-08](SOC-08.md)

| Requirement | Review |
| --- | --- |
| [Refresh data before wear affects reads](IP-NAND-LIFE-01.md) | [Blocked](V-NAND-LIFE-01.md) |
| [Preserve the map through power loss](IP-NAND-LIFE-02.md) | [Test planned](V-NAND-LIFE-02.md) |
| [Measure bandwidth after the stack warms up](IP-NAND-LIFE-03.md) | [Blocked](V-NAND-LIFE-03.md) |
| [Give firmware a clear health report](IP-NAND-LIFE-04.md) | [Test planned](V-NAND-LIFE-04.md) |

## 설계 기록 · 열·내구성·FTL 운영

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → SS-LIFE

마모·교란·전원 장애·열 제한과 FW 경보를 묶어 장시간 운용 조건을 관리한다.

4건 · 시험 예정 2 · 차단 2

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [NAND-LIFE-01](IP-NAND-LIFE-01.md) | 수명과 교란에 따른 판독 한계 | unassessed | [차단](V-NAND-LIFE-01.md) | [hbf_blk · not_run](PNR-hbf_blk.md) / [hbf_mgt · not_run](PNR-hbf_mgt.md) / [media · external](PNR-media.md) |
| [NAND-LIFE-02](IP-NAND-LIFE-02.md) | FTL 원자성·퇴역·예비 소진 | unassessed | [시험 예정](V-NAND-LIFE-02.md) | [hbf_boot · not_run](PNR-hbf_boot.md) / [hbf_blk · not_run](PNR-hbf_blk.md) / [hbf_wr_ctl · not_run](PNR-hbf_wr_ctl.md) |
| [NAND-LIFE-03](IP-NAND-LIFE-03.md) | 열 평형과 지속 대역폭 | unassessed | [차단](V-NAND-LIFE-03.md) | [hbf_mgt · not_run](PNR-hbf_mgt.md) / [package · external](PNR-package.md) |
| [NAND-LIFE-04](IP-NAND-LIFE-04.md) | FW 기동과 유지보수 상태 | unassessed | [시험 예정](V-NAND-LIFE-04.md) | [hbf_mgt · not_run](PNR-hbf_mgt.md) / [software · not_applicable](PNR-software.md) |
