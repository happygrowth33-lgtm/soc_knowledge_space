# Read recovery

`SS-MARGIN` · [Guide](../guide.md) · [Design status](../../index.html)

Verify the stored layout, correction limits and the version returned after a retry.

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → SS-MARGIN · [Open this subsystem](../../index.html#arch/SS-MARGIN)

## Sources and test procedure

[HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59) · [hbf_read.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L38) · [hbf_read.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L77)

**Test setup** · Sweep ECC capacity and retry levels, then move a page between host retry commands. Check every 64-byte result against a versioned reference.

**Pass criterion** · A 4 KiB page needs 512 ECC bytes under the chosen code, plus metadata. Reject an undersized layout. Never mix page generations or report a false loss after relocation.

**Save for review** · Codeword and spare layout, error injection pattern, retry trace, page generation and returned status

Example · [NAND-ECC-03](IP-NAND-ECC-03.md) → [Blocked](V-NAND-ECC-03.md) → [hbf_rd_dir](PNR-hbf_rd_dir.md) · Not run (previously block accepted) · review needed / [hbf_wr_dir](PNR-hbf_wr_dir.md) · Not run (previously block accepted) · review needed / [hbf_dat](PNR-hbf_dat.md) · Not run (previously clock tree) · review needed

## Proposed tests · 4 requirements

1 blocked · 1 if selected · 2 planned

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [NAND-ECC-01](IP-NAND-ECC-01.md) | [SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) | A 4 KiB page holds 64 codewords. Each needs eight extra bytes. Reject layouts with less than 512 spare bytes plus any required metadata. | [Test planned](V-NAND-ECC-01.md) | [hbf_ecc_dec](PNR-hbf_ecc_dec.md) · Not run (previously block accepted)<br>[hbf_dat](PNR-hbf_dat.md) · Not run (previously clock tree) · review needed<br>[media](PNR-media.md) · External review |
| [NAND-ECC-02](IP-NAND-ECC-02.md) | [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) | Measure the remaining error rate, read overhead, area, energy and latency on identical error traces before choosing a code. | [If selected](V-NAND-ECC-02.md) | [hbf_ecc_dec](PNR-hbf_ecc_dec.md) · Not run (previously block accepted)<br>[missing](PNR-missing.md) · Unassigned |
| [NAND-ECC-03](IP-NAND-ECC-03.md) | [HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) | Move the page between attempts. A host retry must restart or report the change if the version changes. One of 64 transfers still returned 0x4 in the earlier test. | [Blocked](V-NAND-ECC-03.md) | [hbf_rd_dir](PNR-hbf_rd_dir.md) · Not run (previously block accepted) · review needed<br>[hbf_wr_dir](PNR-hbf_wr_dir.md) · Not run (previously block accepted) · review needed<br>[hbf_dat](PNR-hbf_dat.md) · Not run (previously clock tree) · review needed |
| [NAND-ECC-04](IP-NAND-ECC-04.md) | [HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) | Distinguish a corrected read, a request to retry and lost data. Check that firmware treats read and write code 0x4 differently. | [Test planned](V-NAND-ECC-04.md) | [hbf_rd_port](PNR-hbf_rd_port.md) · Not run (previously block accepted)<br>[hbf_mgt](PNR-hbf_mgt.md) · Not run (previously block accepted)<br>[software](PNR-software.md) · Not applicable |

## 29 December engineering tests

These results cover the stated scenarios. The original review counts remain above.

| Check | Retest | What ran |
| --- | --- | --- |
| [NAND-ECC-03](V-NAND-ECC-03.md) | Partial | The controller restarted two failed host retries after a matching invalidation. A neighbour write and a different block left the requested retry level unchanged. |

[Open the run report](../../runs/2026-12-29-retry/README.md) · [All follow-ups](../retests.md)

## Read directory evidence · 2026-12-30

Open a verification record to see what each test covers. Shared tests appear under each related requirement.

| Requirement | Verification | Test logs |
| --- | --- | --- |
| [NAND-ECC-03](IP-NAND-ECC-03.md) | [Checks and limits](V-NAND-ECC-03.md) | [DIR-MOVE](../../runs/2026-12-30-directory/sim/move.log) |

[Experiment and limitations](../../runs/2026-12-30-directory/README.md) · [Directory timing](PNR-hbf_rd_dir.md)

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
