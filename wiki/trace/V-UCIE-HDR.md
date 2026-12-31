# Keep acknowledgements out of the flit type

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md)

`V-UCIE-HDR` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Test all 255 sequence values with each of three header settings. Updating bits 13 and 12 must leave the flit type unchanged.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-HDR)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → [IP-UCIE-HDR](IP-UCIE-HDR.md) → V-UCIE-HDR

## Source and evidence

[UCIe 3.0 §3.3.4 · PDF p.80](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27)

Integration test · [Link retries](SS-REPLAY.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-EVTBND](../../runs/2026-12-31-evtbnd/fpga/board.log) | Component | The receiver matched the reference on 45 ACK-valid cycles, including the response number and kind. | Cover reserved encodings, PID fields and exhaustive header mutations. |

[Compare FPGA runs](../FPGA.md)

## 설계 기록 · 재시도 헤더와 NOP

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → [UCIE-HDR](IP-UCIE-HDR.md) → V-UCIE-HDR

**신규 검증 · 시험 예정**

보드의 765조합 대조는 제한된 헤더 시험이다.

## 시험과 합격 기준

순번 1~255와 세 헤더 조합을 반복하고 NOP·금지 인코딩·랩 경계도 별도 대조한다.

## 기존 시험을 조사할 출발점

[ucie/1014](V-ucie-1014.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md)

[상태 해석](../method.md)
