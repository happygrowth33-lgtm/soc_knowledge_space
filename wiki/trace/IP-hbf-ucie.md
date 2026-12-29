# Keep AXI traffic intact across UCIe

**Micro Architecture Planning** · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md) · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md)

`IP-hbf-ucie` · [Guide](../guide.md) · [Design status](../../index.html)

Both ends must agree on the HBF profile, handle backpressure and recover from link errors without losing, duplicating or misrouting data.

**Original review note** · A startup failure blocked the link review. Run the full sequence with both partners, including early requests and recovery.

**Baseline · Blocked** · [Open in the dashboard](../../index.html#req/need/ucie)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → IP-hbf-ucie → [V-hbf-ucie](V-hbf-ucie.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_link_dev](PNR-hbf_link_dev.md)

## Source and acceptance

[hbf_requirements.toml L52](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L52) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.25](../../raw/hbf.pdf#page=25) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27) · [HBF 0.7.0 p.28](../../raw/hbf.pdf#page=28) · [HBF 0.7.0 p.38](../../raw/hbf.pdf#page=38) · [HBF 0.7.0 p.39](../../raw/hbf.pdf#page=39) · [HBF 0.7.0 p.40](../../raw/hbf.pdf#page=40) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78)

Review the [subsystem test](SS-ADAPTER.md) and [Blocked](V-hbf-ucie.md) for this requirement.

## 29 December engineering test

**Partial** · Both RTL link configurations completed their startup trials, and the integrated channels recovered after reset. The isolated Format 6 checks passed on KV260.

**Still open** · Qualify the HBF profile, silent loss and duplication handling, and interoperability with an independent peer.

[Run evidence](../../runs/2026-12-29-retry/README.md#startup) · [All follow-ups](../retests.md)

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-RETRY](../../runs/2026-12-29-retry/fpga/board.log) | Component | Exercised the Format 6 header builder and CRC function in isolation. | Exercise negotiation, flow control, traffic recovery and a real peer. |

[Compare FPGA runs](../FPGA.md)

## 설계 기록 · AXI 전송과 UCIe CRC·재시도

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → `need/ucie` → [검증 blocked](V-hbf-ucie.md)

## 판정할 조건

기동·협상·흐름 제어·오류 복구 및 HBF Profile을 포함한 모든 링크 조건을 통과해야 한다. 상세 조건은 UCIe 카드에서 확인한다.

## 출처

ontology/hbf_requirements.toml:52

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 15, 20, 25, 26, 27, 38, 39, 40, 78

## 관련 설계 노트

- [Format 6 헤더·CRC와 무표시 유실 재현](../link.md) · UCIE p. 80, 82, 92, 93

- [AoU HBF Profile과 호환성 차이](../profile.md) · HBF p. 78 / AOU p. 61, 62, 63, 64, 65, 66, 67

## 구현 기준선

`partial` · 어댑터의 오류 정정 전송은 구현했으나 Basic Profile만 연결한다. 전원 상태와 HBF Profile에 미충족 항목이 있다.

- [rtl/link/hbf_link_cfg.sv L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L129)
- [rtl/link/hbf_link_tx.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_tx.sv#L118)
- [rtl/ucie/ucie_adapter_tx.sv L205](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_tx.sv#L205)

## 추적

[시험·증거·보류 사유](V-hbf-ucie.md) → [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md)
