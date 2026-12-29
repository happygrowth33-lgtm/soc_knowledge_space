# NAND selection

`SS-PROFILE` · [Guide](../guide.md) · [Design status](../../index.html)

Distinguish measured device data from prototype results, announcements and project targets.

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → SS-PROFILE · [Open this subsystem](../../index.html#arch/SS-PROFILE)

## Sources and test procedure

[SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17) · [SkyHigh Rev. R p.34](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=34) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16)

**Test setup** · Select each of the five profiles in turn. Compare the claimed page layout, cell type and read-time basis against its source and try the current ECC layout.

**Pass criterion** · Unpublished fields remain unknown. The SkyHigh 4 KiB page with 256 spare bytes fails the 512-byte ECC budget. A model or announcement cannot enable device-specific production settings.

**Save for review** · Profile ID and source edition, field-by-field comparison, rejected configuration and reason

Example · [NAND-REF-01](IP-NAND-REF-01.md) → [Test planned](V-NAND-REF-01.md) → [model](PNR-model.md) · Not applicable / [media](PNR-media.md) · External review

## Proposed tests · 5 requirements

3 blocked · 2 planned

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [NAND-REF-01](IP-NAND-REF-01.md) | [SkyHigh Rev. R p.1](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=1) · [SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17) · [SkyHigh Rev. R p.34](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=34) | Use the 4 Gb S34ML04G3 as a reference for device discovery. A 4 KiB page has 256 spare bytes, too few for the current 512-byte error correction layout. | [Test planned](V-NAND-REF-01.md) | [model](PNR-model.md) · Not applicable<br>[media](PNR-media.md) · External review |
| [NAND-REF-02](IP-NAND-REF-02.md) | [SK hynix TLC](https://news.skhynix.co.kr/mass-production-of-321-layer-nand/) · [SK hynix QLC](https://news.skhynix.co.kr/begin-supply-321-layer-qlc-nand-cssd/) | Use the published 1 Tb capacity for the SK hynix TLC die. Wait for the part number, timing and error data before configuring a device. Keep QLC settings separate. | [Blocked](V-NAND-REF-02.md) | [media](PNR-media.md) · External review |
| [NAND-REF-03](IP-NAND-REF-03.md) | [SK hynix V10](https://news.skhynix.com/en/hbf-at-fms-2026/) | Use the SK hynix V10 announcement as a comparison point. Confirm energy per useful byte on matched workloads before assigning a power budget. | [Blocked](V-NAND-REF-03.md) | [media](PNR-media.md) · External review<br>[package](PNR-package.md) · External review |
| [NAND-REF-04](IP-NAND-REF-04.md) | [XL-FLASH](https://www.kioxia.com/en-jp/business/memory/xlflash.html) · [XL-FLASH Gen3](https://www.kioxia.com/en-jp/business/news/2026/20261125-1.html) | KIOXIA reports a 3 µs average for the Gen3 prototype. Model that case separately until the page size, tail latency and independent plane count are known. | [Test planned](V-NAND-REF-04.md) | [model](PNR-model.md) · Not applicable<br>[media](PNR-media.md) · External review |
| [NAND-REF-05](IP-NAND-REF-05.md) | [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) | Start with a 4 KiB logical page, 128 independent planes per channel and a 2 µs sense time. Confirm the pins, timing and concurrency rules with the supplier. | [Blocked](V-NAND-REF-05.md) | [hbf_cmd](PNR-hbf_cmd.md) · Not run (previously block accepted)<br>[hbf_dat](PNR-hbf_dat.md) · Not run (previously clock tree) · review needed<br>[media](PNR-media.md) · External review |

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
