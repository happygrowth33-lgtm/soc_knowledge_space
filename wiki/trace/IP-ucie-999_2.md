# Replay damaged traffic in order

**Micro Architecture Planning** · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md)

`IP-ucie-999_2` · [Guide](../guide.md) · [Design status](../../index.html)

Drop, repeat and corrupt flits. Compare the delivered data with the original stream and flag every missing or duplicated transfer.

**Original review note** · A later test found a problem. With no error signal from the partner, plain mode delivered bad data in all 20 drop trials and all 20 duplicate trials.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/999_2)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → IP-ucie-999_2 → [V-ucie-999_2](V-ucie-999_2.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md)

## Source and acceptance

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Review the [subsystem test](SS-ADAPTER.md) and [Passed](V-ucie-999_2.md) for this requirement.

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-EVTBND](../../runs/2026-12-31-evtbnd/fpga/board.log) | Component | The event-window RTL reported 21 sequence errors and 156 accepted payloads. All eight deliberate comparison errors were detected. | Prove ordering across repeated losses and ACK drops with a sender and a complete link. |

[Compare FPGA runs](../FPGA.md)

## 설계 기록 · 플릿 재전송과 순서 보존

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → `ucie/999_2` → [검증 pass](V-ucie-999_2.md)

## 판정할 조건

손상·유실·중복 플릿, ACK 유실과 연속 오류를 주입한다. 정상 데이터가 순서대로 한 번씩 전달되어야 한다.

## 출처

HBF v0.7 · L999

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 26

## 관련 설계 노트

- [Format 6 헤더·CRC와 무표시 유실 재현](../link.md) · UCIE p. 80, 82, 92, 93

- [검증 기록과 FPGA 적용 범위](../lab.md)

## 구현 기준선

`full` · 시간 초과·재전송과 수신 CRC 오류를 처리한다.

- [rtl/ucie/ucie_adapter_rx.sv L182](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_rx.sv#L182)
- [rtl/ucie/ucie_adapter_tx.sv L121](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_tx.sv#L121)

## 추적

[시험·증거·보류 사유](V-ucie-999_2.md) → [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)

**후속 관찰**

경고 · 상대의 오류 표시가 없는 일반 모드에서 유실과 중복이 각각 20/20회 잘못된 데이터로 전달됐다. 내부 확장 모드와 분리해 검토한다.

## 관련 신규 조건

[UCIE-CRC](IP-UCIE-CRC.md) · [UCIE-REPLAY](IP-UCIE-REPLAY.md) · [UCIE-LOSS](IP-UCIE-LOSS.md) · [UCIE-CANCEL](IP-UCIE-CANCEL.md) · [UCIE-BER](IP-UCIE-BER.md) · [UCIE-GOLD](IP-UCIE-GOLD.md)
