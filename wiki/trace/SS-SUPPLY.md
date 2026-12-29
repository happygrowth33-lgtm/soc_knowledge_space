# NAND bandwidth

`SS-SUPPLY` · [Guide](../guide.md) · [Design status](../../index.html)

Compare the limits of planes, logical units, the scheduler and the bus with measured throughput.

SoC requirement · [SOC-08](SOC-08.md)

| Requirement | Review |
| --- | --- |
| [How many planes can feed one channel?](IP-NAND-BW-01.md) | [Test planned](V-NAND-BW-01.md) |
| [Overlap reads across independent planes](IP-NAND-BW-02.md) | [Test planned](V-NAND-BW-02.md) |
| [Measure all 16 channels at once](IP-NAND-BW-03.md) | [Blocked](V-NAND-BW-03.md) |
| [Check the supported speed grades](IP-NAND-BW-04.md) | [Test planned](V-NAND-BW-04.md) |

## 설계 기록 · NAND 병렬성과 유효 공급량

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → SS-SUPPLY

스케줄러·플레인·LUN·버스 한계와 실측 대역폭을 분리해 산정하고 채널 동시성을 확인한다.

4건 · 시험 예정 3 · 차단 1

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [NAND-BW-01](IP-NAND-BW-01.md) | 플레인 공급량 하한 | unassessed | [시험 예정](V-NAND-BW-01.md) | [model · not_applicable](PNR-model.md) / [hbf_rd_core · not_run](PNR-hbf_rd_core.md) |
| [NAND-BW-02](IP-NAND-BW-02.md) | 다중 플레인·LUN 중첩 | unassessed | [시험 예정](V-NAND-BW-02.md) | [hbf_cmd · not_run](PNR-hbf_cmd.md) / [hbf_dat · not_run](PNR-hbf_dat.md) / [hbf_rd_dir · not_run](PNR-hbf_rd_dir.md) |
| [NAND-BW-03](IP-NAND-BW-03.md) | 전 채널 SG3 유효 대역폭 | unassessed | [차단](V-NAND-BW-03.md) | [hbf_base_die_ch · not_run](PNR-hbf_base_die_ch.md) / [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md) / [system · external](PNR-system.md) |
| [NAND-BW-04](IP-NAND-BW-04.md) | 속도 등급과 스택 구성 | unassessed | [시험 예정](V-NAND-BW-04.md) | [hbf_mgt · not_run](PNR-hbf_mgt.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) |
