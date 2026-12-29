# Keep retries on the same page version

**Micro Architecture Planning** · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md)

`V-NAND-ECC-03` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Move the page between attempts. A host retry must restart or report the change if the version changes. One of 64 transfers still returned 0x4 in the earlier test.

**Original review note** · In the host retry test, 1 of 64 transfers returned 0x4 after a rewrite. Agree on how to identify the page version across commands.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/NAND-ECC-03)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → [IP-NAND-ECC-03](IP-NAND-ECC-03.md) → V-NAND-ECC-03

## Source and evidence

[HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60)

Integration test · [Read recovery](SS-MARGIN.md)

### Physical targets

[hbf_rd_dir](PNR-hbf_rd_dir.md) · Not run (previously block accepted) · review needed<br>[hbf_wr_dir](PNR-hbf_wr_dir.md) · Not run (previously block accepted) · review needed<br>[hbf_dat](PNR-hbf_dat.md) · Not run (previously clock tree) · review needed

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

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → [NAND-ECC-03](IP-NAND-ECC-03.md) → V-NAND-ECC-03

**신규 검증 · 차단**

host_repeats에서 별도 명령 사이 재기록 시 1/64개 전송 단위가 0x4였다. 세대 처리 계약이 필요하다.

## 시험과 합격 기준

페이지 이동·재기록을 각 단계 사이에 주입한다. 64개 전송 단위 모두 같은 세대여야 하며 정상 페이지의 허위 UECC·퇴역은 0건이다.

## 기존 시험을 조사할 출발점

[nand/N29](V-nand-N29.md) · [nand/N30](V-nand-N30.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_rd_dir · not_run](PNR-hbf_rd_dir.md) / [hbf_wr_dir · not_run](PNR-hbf_wr_dir.md) / [hbf_dat · not_run](PNR-hbf_dat.md)

[상태 해석](../method.md)
