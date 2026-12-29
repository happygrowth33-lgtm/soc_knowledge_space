# Track flow control per channel

**Micro Architecture Planning** · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md)

`IP-ucie-3357` · [Guide](../guide.md) · [Design status](../../index.html)

Exhaust credits on one channel and ensure the others continue to make progress without overspending their own credits.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/3357)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → IP-ucie-3357 → [V-ucie-3357](V-ucie-3357.md)

Physical design · [hbf_link_dev](PNR-hbf_link_dev.md) · [npu_link_host](PNR-npu_link_host.md)

## Source and acceptance

[HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78)

Review the [subsystem test](SS-AOU.md) and [Passed](V-ucie-3357.md) for this requirement.

## 설계 기록 · 채널별 흐름 제어

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → `ucie/3357` → [검증 pass](V-ucie-3357.md)

## 판정할 조건

AR·R·AW·W·B 각각에 정지를 주어 다른 채널·포트가 진행함을 확인한다. 크레딧 없는 전송은 0건이어야 한다.

## 출처

HBF v0.7 · L3357

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 78

## 관련 설계 노트

- [AoU HBF Profile과 호환성 차이](../profile.md) · HBF p. 78 / AOU p. 61, 62, 63, 64, 65, 66, 67

## 구현 기준선

`full` · 포트와 AXI 채널 단위의 크레딧 잔액을 관리한다.

- [rtl/link/hbf_link_give.sv L46](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_give.sv#L46)
- [rtl/link/hbf_link_give.sv L64](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_give.sv#L64)

## 추적

[시험·증거·보류 사유](V-ucie-3357.md) → [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md)

## 관련 신규 조건

[UCIE-AXI](IP-UCIE-AXI.md)
