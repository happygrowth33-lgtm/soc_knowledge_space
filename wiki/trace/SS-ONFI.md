# ONFI discovery

`SS-ONFI` · [Guide](../guide.md) · [Design status](../../index.html)

Validate each parameter page before selecting a supported mode. Test the core bus separately.

SoC requirement · [SOC-07](SOC-07.md)

| Requirement | Review |
| --- | --- |
| [Check the device before enabling writes](IP-NAND-ONFI-01.md) | [Test planned](V-NAND-ONFI-01.md) |
| [Train at a speed both ends support](IP-NAND-ONFI-02.md) | [If selected](V-NAND-ONFI-02.md) |
| [Compare interfaces in the same units](IP-NAND-ONFI-03.md) | [Test planned](V-NAND-ONFI-03.md) |
| [Check the ready signal at timing limits](IP-NAND-ONFI-04.md) | [Test planned](V-NAND-ONFI-04.md) |

## 설계 기록 · ONFI 장치 탐색과 전송

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → SS-ONFI

파라미터 페이지를 검증한 후 해당 장치가 광고한 모드만 선택한다. 코어 버스와 변환 계층을 따로 시험한다.

4건 · 시험 예정 3 · 조건부 1

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [NAND-ONFI-01](IP-NAND-ONFI-01.md) | 부팅 시 장치 식별 | unassessed | [시험 예정](V-NAND-ONFI-01.md) | [hbf_boot · not_run](PNR-hbf_boot.md) / [missing · unallocated](PNR-missing.md) |
| [NAND-ONFI-02](IP-NAND-ONFI-02.md) | ONFI 6.0 고속 모드 | unassessed | [조건부](V-NAND-ONFI-02.md) | [phy · external](PNR-phy.md) / [missing · unallocated](PNR-missing.md) |
| [NAND-ONFI-03](IP-NAND-ONFI-03.md) | 경로와 처리량 단위 분리 | unassessed | [시험 예정](V-NAND-ONFI-03.md) | [model · not_applicable](PNR-model.md) / [missing · unallocated](PNR-missing.md) |
| [NAND-ONFI-04](IP-NAND-ONFI-04.md) | 타이밍·순서·장애 복구 | unassessed | [시험 예정](V-NAND-ONFI-04.md) | [hbf_cmd · not_run](PNR-hbf_cmd.md) / [hbf_wr_ctl · not_run](PNR-hbf_wr_ctl.md) / [media · external](PNR-media.md) |
