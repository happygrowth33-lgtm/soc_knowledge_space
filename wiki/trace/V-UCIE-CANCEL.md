# Cancel a damaged flit before AXI sees it

**Micro Architecture Planning** · [MA-PROPOSED-IFACE · UCIe boundary handshakes](../microarchitecture/MA-PROPOSED-IFACE.md)

`V-UCIE-CANCEL` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Corrupt either half while the receiver is stalled. Check that the cancelled copy is discarded and the corrected replay completes exactly once.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-CANCEL)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → [IP-UCIE-CANCEL](IP-UCIE-CANCEL.md) → V-UCIE-CANCEL

## Source and evidence

[UCIe 3.0 §10.2.4 · PDF p.549](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.5 · PDF p.551](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.7 · PDF p.92](https://www.uciexpress.org/3-0-spec-download)

Integration test · [FDI and RDI](SS-IFACE.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-EVTBND](../../runs/2026-12-31-evtbnd/fpga/board.log) | Component | All 145 cancel assertions matched the reference at the RX boundary. | Confirm cancelled data never reaches AXI or application state. |

[Compare FPGA runs](../FPGA.md)

## 설계 기록 · 저지연 플릿의 수신 취소

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → [UCIE-CANCEL](IP-UCIE-CANCEL.md) → V-UCIE-CANCEL

**신규 검증 · 시험 예정**

FDI 취소 시점과 상위 계층 확정 시점을 함께 기록한다.

## 시험과 합격 기준

각 구간의 마지막 바이트 및 CRC 오류를 역압과 교차한다. 취소 뒤 재전송한 올바른 데이터가 한 번만 완료되어야 한다.

## 기존 시험을 조사할 출발점

[ucie/999_2](V-ucie-999_2.md) · [ucie/1314](V-ucie-1314.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md)

[상태 해석](../method.md)
