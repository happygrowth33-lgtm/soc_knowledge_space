# Read the right copy when a page moves

**Micro Architecture Planning** · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md) · [MA-READ-RETRY · Read retry and remap](../microarchitecture/MA-READ-RETRY.md)

`V-nand-N30` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

If a page moves during a retry, keep reading the same version or restart safely. Never report a healthy page as lost or return data from another version.

**Original review note** · All three original retry cases passed after the fix. When the host rewrote the page between commands, 1 of 64 transfers still returned 0x4.

**Baseline · Blocked** · [Open in the dashboard](../../index.html#req/nand/N30)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → [IP-nand-N30](IP-nand-N30.md) → V-nand-N30

## Source and evidence

[hbf_read.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L38) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Integration test · [Error correction and retry](SS-ECC.md)

### Physical targets

[hbf_rd_dir](PNR-hbf_rd_dir.md) · Block accepted · review needed<br>[hbf_wr_dir](PNR-hbf_wr_dir.md) · Block accepted · review needed<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed

## 29 December engineering test

**Scenario passed** · Both host-retry cases failed on the earlier RTL. A later retry now restarts at level 0 when the failed row tag survives invalidation. All 64 replacement beats matched. Both the block loss count and SMART loss count stayed at zero.

**Still open** · Firmware must restart at level 0 after a write, even if the tag has been evicted. Qualify concurrent callers and check the version after eviction.

[Run evidence](../../runs/2026-12-29-retry/README.md#retry) · [All follow-ups](../retests.md)

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-RETRY](../../runs/2026-12-29-retry/fpga/board.log) | Scenario | Checked the host retry state after four invalidations covering the same page, a neighbour, the same block and a different block. | The replacement payload was checked over 64 beats in simulation. Exercise a real move and compare the payload on hardware. |

[Compare FPGA runs](../FPGA.md)

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [DIR-MOVE](../../runs/2026-12-30-directory/sim/move.log) · Verilator | Exercise page moves, verify the new payload and check both loss counters. | 9/9 tests |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 매핑 변경 중 재시도 데이터 일관성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → [nand/N30](IP-nand-N30.md) → V-nand-N30

**검증 기준선 · blocked**

문장별 근거 · need/ecc · finding/own.2 · tb/hbf_top/test_hbf_top_move.py::level_kept / tb/hbf_top/test_hbf_top_move.py::two_wait / tb/hbf_top/test_hbf_top_move.py::false_losses

페이지 이동과 단계 변경을 겹치고 원본·오류 정보·이벤트를 비교한 뒤 own.2 종료 시험을 통과한다.

## 후속 관찰

수정 전 실패 3건을 재현했다. 수정 후 세 반례가 모두 통과했다. 이 시점에는 호스트가 명령 사이에 같은 페이지를 다시 쓰는 문제가 남았다. 후속 시험에서 태그가 남아 있는 경우 교체 데이터 64개 전송 단위 모두 일치했다. 태그 교체 이후는 추가 검증이 필요하다.

[시험 조건 및 한계](../lab.md)

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)
