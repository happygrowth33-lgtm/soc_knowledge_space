# ONFI discovery

`SS-ONFI` · [Guide](../guide.md) · [Design status](../../index.html)

Validate each parameter page before selecting a supported mode. Test the core bus separately.

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → SS-ONFI · [Open this subsystem](../../index.html#arch/SS-ONFI)

## Sources and test procedure

[ONFI 2.2 p.107](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=107) · [ONFI 2.2 p.124](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=124) · [SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17)

**Test setup** · Boot with one valid parameter page, a corrupted copy and conflicting valid copies. Repeat with no trustworthy copy and request an unsupported mode.

**Pass criterion** · Only a supported, validated device configuration enables writes and erases. Invalid signatures, CRC errors or unresolved conflicts leave destructive commands disabled.

**Save for review** · Device ID, parameter copy results, selected revision, negotiated mode and command log

Example · [NAND-ONFI-01](IP-NAND-ONFI-01.md) → [Test planned](V-NAND-ONFI-01.md) → [hbf_boot](PNR-hbf_boot.md) · Not run (previously block accepted) / [missing](PNR-missing.md) · Unassigned

## Proposed tests · 4 requirements

1 if selected · 3 planned

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [NAND-ONFI-01](IP-NAND-ONFI-01.md) | [ONFI 2.2 p.107](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=107) · [ONFI 2.2 p.124](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=124) · [SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17) | Validate the ONFI signature, revision and checksum on each parameter page. Block writes and erases if no trustworthy copy remains. | [Test planned](V-NAND-ONFI-01.md) | [hbf_boot](PNR-hbf_boot.md) · Not run (previously block accepted)<br>[missing](PNR-missing.md) · Unassigned |
| [NAND-ONFI-02](IP-NAND-ONFI-02.md) | [ONFI 6.0](https://onfi.org/files/ONFI_6_0_Final.pdf) · [SkyHigh Rev. R p.1](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=1) | Try up to 4,800 MT/s only on a compatible ONFI 6.0 device. For an 8-bit bus, 4.8 GB/s is the raw ceiling before overhead. | [If selected](V-NAND-ONFI-02.md) | [phy](PNR-phy.md) · External review<br>[missing](PNR-missing.md) · Unassigned |
| [NAND-ONFI-03](IP-NAND-ONFI-03.md) | [Micron G9](https://www.micron.com/products/storage/nand-flash/g9-nand) · [Toggle DDR](https://apac.kioxia.com/en-apac/about/news/2026/20260804-2.html) · [ONFI 6.0](https://onfi.org/files/ONFI_6_0_Final.pdf) · [+1 more](IP-NAND-ONFI-03.md) | Keep ONFI, Toggle DDR and the HBF core bus separate. A pin transfer rate alone cannot tell us how long a cell read takes. | [Test planned](V-NAND-ONFI-03.md) | [model](PNR-model.md) · Not applicable<br>[missing](PNR-missing.md) · Unassigned |
| [NAND-ONFI-04](IP-NAND-ONFI-04.md) | [SkyHigh Rev. R p.34](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=34) · [ONFI 2.2 p.107](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=107) | Try reads, programs, erases and resets just before and after each timing limit. Reject early completions and unintended repeats. | [Test planned](V-NAND-ONFI-04.md) | [hbf_cmd](PNR-hbf_cmd.md) · Not run (previously block accepted)<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Not run (previously block accepted) · review needed<br>[media](PNR-media.md) · External review |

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
