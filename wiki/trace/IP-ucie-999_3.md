# Enter or decline a low-power state safely

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md)

`IP-ucie-999_3` · [Guide](../guide.md) · [Design status](../../index.html)

Request L1 and L2 under load. Check the response and verify that neither partner loses track of outstanding traffic.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/ucie/999_3)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → IP-ucie-999_3 → [V-ucie-999_3](V-ucie-999_3.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md)

## Source and acceptance

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Review the [subsystem test](SS-ADAPTER.md) and [Needs evidence](V-ucie-999_3.md) for this requirement.

## 설계 기록 · 저전력 L1·L2

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → `ucie/999_3` → [검증 gap](V-ucie-999_3.md)

## 판정할 조건

L1과 L2 각각에 대해 양단 진입·유휴·복귀 후 상태와 데이터가 보존돼야 한다.

## 출처

HBF v0.7 · L999

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 26

## 구현 기준선

`absent` · 저전력 상태 진입 대신 L1·L2 요청을 거절한다. 거절 시험 통과는 진입과 복귀를 보장하지 않는다.

- [rtl/ucie/ucie_adapter_lsm.sv L144](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L144)

## 추적

[시험·증거·보류 사유](V-ucie-999_3.md) → [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)

## 관련 신규 조건

[UCIE-PM](IP-UCIE-PM.md) · [UCIE-STALL](IP-UCIE-STALL.md)
