# Keep retries on the same page version

**Micro Architecture Planning** · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md)

`IP-NAND-ECC-03` · [Guide](../guide.md) · [Design status](../../index.html)

Move the page between attempts. A host retry must restart or report the change if the version changes. One of 64 transfers still returned 0x4 in the earlier test.

**Original review note** · In the host retry test, 1 of 64 transfers returned 0x4 after a rewrite. Agree on how to identify the page version across commands.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/NAND-ECC-03)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → IP-NAND-ECC-03 → [V-NAND-ECC-03](V-NAND-ECC-03.md)

Physical design · [hbf_rd_dir](PNR-hbf_rd_dir.md) · [hbf_wr_dir](PNR-hbf_wr_dir.md) · [hbf_dat](PNR-hbf_dat.md)

## Source and acceptance

[HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60)

Review the [subsystem test](SS-MARGIN.md) and [Blocked](V-NAND-ECC-03.md) for this requirement.

## 29 December engineering test

**Partial** · The controller restarted two failed host retries after a matching invalidation. A neighbour write and a different block left the requested retry level unchanged.

**Still open** · Define a host-visible version contract. The resident tag cannot identify past rewrites after eviction or reset.

[Run evidence](../../runs/2026-12-29-retry/README.md#retry) · [All follow-ups](../retests.md)

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-RETRY](../../runs/2026-12-29-retry/fpga/board.log) | Scenario | Exercised four page invalidation cases during host retry. | Page generation, data comparison, eviction and reset remain open on hardware. |

[Compare FPGA runs](../FPGA.md)

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [DIR-MOVE](../../runs/2026-12-30-directory/sim/move.log) · Verilator | Exercise page moves, verify the new payload and check both loss counters. | 9/9 tests |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 적응형 읽기와 매핑 세대

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → NAND-ECC-03 → [차단](V-NAND-ECC-03.md)

**신규 설계 조건 · 검토 초안**

자동 재시도는 같은 물리 복사본을 고정한다. 호스트 재시도 도중 세대가 바뀌면 새 레벨 0부터 시작하거나 명시적으로 무효화한다.

## 근거와 적용 판본

[HBF p.41](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · [HBF p.60](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[nand/N29](IP-nand-N29.md) · [nand/N30](IP-nand-N30.md)

검토할 코드 · [rtl/hbf/hbf_rd_plane.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_rd_plane.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-05](IP-NAND-REF-05.md)

FW 관측점 · [RDCFG](../fw/registers.md#rdcfg) · [BLKCFG](../fw/registers.md#blkcfg) · [STAT](../fw/registers.md#stat)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-ECC-03.md) → [hbf_rd_dir · not_run](PNR-hbf_rd_dir.md) / [hbf_wr_dir · not_run](PNR-hbf_wr_dir.md) / [hbf_dat · not_run](PNR-hbf_dat.md)
