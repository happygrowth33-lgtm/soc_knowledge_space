# Return AXI responses to the right requester

**Micro Architecture Planning** · [MA-ID · Transaction identity](../microarchitecture/MA-ID.md) · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md)

`IP-ucie-1314` · [Guide](../guide.md) · [Design status](../../index.html)

Mix ports, IDs and traffic directions while stalling the receiver. Every response must return to the port that issued the request.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/1314)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → IP-ucie-1314 → [V-ucie-1314](V-ucie-1314.md)

Physical design · [hbf_link_dev](PNR-hbf_link_dev.md) · [npu_link_host](PNR-npu_link_host.md)

## Source and acceptance

[HBF 0.7.0 p.39](../../raw/hbf.pdf#page=39)

Review the [subsystem test](SS-AOU.md) and [Passed](V-ucie-1314.md) for this requirement.

## 설계 기록 · AXI 응답 귀속

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → `ucie/1314` → [검증 pass](V-ucie-1314.md)

## 판정할 조건

읽기와 쓰기 모두에서 ID, USER, 상태 및 마지막 beat를 송수신 대조한다. 같은 하위 ID의 동시 요청과 오류 응답을 포함한다.

## 출처

HBF v0.7 · L1314

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 39

## 관련 설계 노트

- [AoU HBF Profile과 호환성 차이](../profile.md) · HBF p. 78 / AOU p. 61, 62, 63, 64, 65, 66, 67

## 구현 기준선

`full` · 명령과 응답의 ID·사용자 비트·상태·마지막 표시를 변환한다.

- [rtl/link/hbf_link_core.sv L157](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L157)
- [rtl/link/hbf_link_rx.sv L187](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_rx.sv#L187)
- [rtl/link/hbf_link_tx.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_tx.sv#L118)

## 추적

[시험·증거·보류 사유](V-ucie-1314.md) → [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md)

## 관련 신규 조건

[UCIE-AXI](IP-UCIE-AXI.md) · [UCIE-FDI](IP-UCIE-FDI.md) · [UCIE-CANCEL](IP-UCIE-CANCEL.md)
