# NAND selection

`SS-PROFILE` · [Guide](../guide.md) · [Design status](../../index.html)

Distinguish measured device data from prototype results, announcements and project targets.

SoC requirement · [SOC-07](SOC-07.md)

| Requirement | Review |
| --- | --- |
| [Check basic operations with SkyHigh SLC](IP-NAND-REF-01.md) | [Test planned](V-NAND-REF-01.md) |
| [Check what a 321-layer TLC die can support](IP-NAND-REF-02.md) | [Blocked](V-NAND-REF-02.md) |
| [Measure the power cost of a 375-layer die](IP-NAND-REF-03.md) | [Blocked](V-NAND-REF-03.md) |
| [Explore a 3 µs read with XL-FLASH](IP-NAND-REF-04.md) | [Test planned](V-NAND-REF-04.md) |
| [Define what the HBF core die must deliver](IP-NAND-REF-05.md) | [Blocked](V-NAND-REF-05.md) |

## 설계 기록 · NAND 후보와 근거

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → SS-PROFILE

장치·발표·프로토타입·설계 가정의 경계를 유지하고 같은 단위와 출처로 조회한다.

5건 · 시험 예정 2 · 차단 3

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [NAND-REF-01](IP-NAND-REF-01.md) | 4 Gb SLC 기능 기준 | unassessed | [시험 예정](V-NAND-REF-01.md) | [model · not_applicable](PNR-model.md) / [media · external](PNR-media.md) |
| [NAND-REF-02](IP-NAND-REF-02.md) | SK hynix 321단 1 Tb TLC | unassessed | [차단](V-NAND-REF-02.md) | [media · external](PNR-media.md) |
| [NAND-REF-03](IP-NAND-REF-03.md) | V10 375단 전력 효율 비교 | unassessed | [차단](V-NAND-REF-03.md) | [media · external](PNR-media.md) / [package · external](PNR-package.md) |
| [NAND-REF-04](IP-NAND-REF-04.md) | XL-FLASH Gen3 저지연 비교 | unassessed | [시험 예정](V-NAND-REF-04.md) | [model · not_applicable](PNR-model.md) / [media · external](PNR-media.md) |
| [NAND-REF-05](IP-NAND-REF-05.md) | HBF 내부 코어 계약 | unassessed | [차단](V-NAND-REF-05.md) | [hbf_cmd · not_run](PNR-hbf_cmd.md) / [hbf_dat · not_run](PNR-hbf_dat.md) / [media · external](PNR-media.md) |
