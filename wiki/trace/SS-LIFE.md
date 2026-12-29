# Device lifetime

`SS-LIFE` · [Guide](../guide.md) · [Design status](../../index.html)

Measure the effects of wear, heat, read disturb and power loss. Check the warnings firmware receives.

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → SS-LIFE · [Open this subsystem](../../index.html#arch/SS-LIFE)

## Sources and test procedure

[HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118) · [npu_hbf_design.md L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md#L10)

**Test setup** · Test fresh and worn media at matched temperature and load. Track refresh, error correction and thermal throttling over an extended read run.

**Pass criterion** · Data and counters remain consistent through refresh and restart. Report steady-state throughput and error distribution. Qualification stays open until the supplier limits and cooling envelope are agreed.

**Save for review** · Wear history, measured power per useful byte, temperature trace, corrected and lost data counts and throughput

Example · [NAND-LIFE-03](IP-NAND-LIFE-03.md) → [Blocked](V-NAND-LIFE-03.md) → [hbf_mgt](PNR-hbf_mgt.md) · Not run (previously block accepted) / [package](PNR-package.md) · External review

## Proposed tests · 4 requirements

2 blocked · 2 planned

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [NAND-LIFE-01](IP-NAND-LIFE-01.md) | [SkyHigh Rev. R p.1](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=1) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) | Measure errors over temperature, erase cycles, age and repeated reads. Set a refresh point with margin for the worst supported conditions. | [Blocked](V-NAND-LIFE-01.md) | [hbf_blk](PNR-hbf_blk.md) · Not run (previously block accepted)<br>[hbf_mgt](PNR-hbf_mgt.md) · Not run (previously block accepted)<br>[media](PNR-media.md) · External review |
| [NAND-LIFE-02](IP-NAND-LIFE-02.md) | [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) | Interrupt the move before each commit point. Reboot with one complete mapping and verify that firmware receives the last-spare warning. | [Test planned](V-NAND-LIFE-02.md) | [hbf_boot](PNR-hbf_boot.md) · Not run (previously block accepted)<br>[hbf_blk](PNR-hbf_blk.md) · Not run (previously block accepted)<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Not run (previously block accepted) · review needed |
| [NAND-LIFE-03](IP-NAND-LIFE-03.md) | [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) · [SK hynix V10](https://news.skhynix.com/en/hbf-at-fms-2026/) | Run error correction, refresh and retries together. Record temperature, power and useful throughput before and after the temperature settles. | [Blocked](V-NAND-LIFE-03.md) | [hbf_mgt](PNR-hbf_mgt.md) · Not run (previously block accepted)<br>[package](PNR-package.md) · External review |
| [NAND-LIFE-04](IP-NAND-LIFE-04.md) | [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) | Read the geometry, selected speed and error counters after each reset. Clear only serviced interrupt bits and preserve the separate temperature history. | [Test planned](V-NAND-LIFE-04.md) | [hbf_mgt](PNR-hbf_mgt.md) · Not run (previously block accepted)<br>[software](PNR-software.md) · Not applicable |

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
