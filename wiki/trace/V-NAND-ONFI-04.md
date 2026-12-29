# Check the ready signal at timing limits

**Micro Architecture Planning** · [MA-PROPOSED-ONFI · NAND device bring-up](../microarchitecture/MA-PROPOSED-ONFI.md)

`V-NAND-ONFI-04` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Try reads, programs, erases and resets just before and after each timing limit. Reject early completions and unintended repeats.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-ONFI-04)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → [IP-NAND-ONFI-04](IP-NAND-ONFI-04.md) → V-NAND-ONFI-04

## Source and evidence

[SkyHigh Rev. R p.34](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=34) · [ONFI 2.2 p.107](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf#page=107)

Integration test · [ONFI discovery](SS-ONFI.md)

### Physical targets

[hbf_cmd](PNR-hbf_cmd.md) · Not run (previously block accepted)<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Not run (previously block accepted) · review needed<br>[media](PNR-media.md) · External review

## 설계 기록 · 타이밍·순서·장애 복구

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → [NAND-ONFI-04](IP-NAND-ONFI-04.md) → V-NAND-ONFI-04

**신규 검증 · 시험 예정**

축소 시간 모델과 실물 타이밍 표를 각각 판정한다.

## 시험과 합격 기준

각 경계 전·후 한 사이클, 시간 초과, busy 중 reset, 역순 기록을 주입한다. 조기 성공과 무단 재발행은 0건이어야 한다.

## 기존 시험을 조사할 출발점

[nand/N08](V-nand-N08.md) · [nand/N21](V-nand-N21.md) · [nand/N22](V-nand-N22.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[hbf_cmd · not_run](PNR-hbf_cmd.md) / [hbf_wr_ctl · not_run](PNR-hbf_wr_ctl.md) / [media · external](PNR-media.md)

[상태 해석](../method.md)
