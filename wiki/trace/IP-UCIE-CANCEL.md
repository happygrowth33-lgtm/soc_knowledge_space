# Cancel a damaged flit before AXI sees it

**Micro Architecture Planning** · [MA-PROPOSED-IFACE · UCIe boundary handshakes](../microarchitecture/MA-PROPOSED-IFACE.md)

`IP-UCIE-CANCEL` · [Guide](../guide.md) · [Design status](../../index.html)

Corrupt either half while the receiver is stalled. Check that the cancelled copy is discarded and the corrected replay completes exactly once.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-CANCEL)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → IP-UCIE-CANCEL → [V-UCIE-CANCEL](V-UCIE-CANCEL.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_link_dev](PNR-hbf_link_dev.md)

## Source and acceptance

[UCIe 3.0 §10.2.4 · PDF p.549](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.5 · PDF p.551](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.7 · PDF p.92](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-IFACE.md) and [Test planned](V-UCIE-CANCEL.md) for this requirement.

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-EVTBND](../../runs/2026-12-31-evtbnd/fpga/board.log) | Component | All 145 cancel assertions matched the reference at the RX boundary. | Confirm cancelled data never reaches AXI or application state. |

[Compare FPGA runs](../FPGA.md)

## 설계 기록 · 저지연 플릿의 수신 취소

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → UCIE-CANCEL → [시험 예정](V-UCIE-CANCEL.md)

**신규 설계 조건 · 검토 초안**

첫 구간 또는 둘째 구간이 손상되면 취소된 데이터가 AXI에 정상 반영되지 않도록 한다.

## 근거와 적용 판본

[UCIe §10.2.4 · p.549–550](UCIe-10.md) · [UCIe §10.2.5 · p.551–552](UCIe-10.md) · [UCIe §3.7 · p.92](UCIe-3.md)

## 기존 설계와의 관계

[ucie/999_2](IP-ucie-999_2.md) · [ucie/1314](IP-ucie-1314.md)

검토할 코드 · [rtl/ucie/ucie_adapter_rx.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter_rx.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-CANCEL.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md)
