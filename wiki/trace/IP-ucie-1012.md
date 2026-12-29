# Read the link capabilities

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md)

`IP-ucie-1012` · [Guide](../guide.md) · [Design status](../../index.html)

Compare the link’s advertised capabilities with the configuration that firmware discovers and the mode the endpoints select.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/ucie/1012)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → IP-ucie-1012 → [V-ucie-1012](V-ucie-1012.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md)

## Source and acceptance

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Review the [subsystem test](SS-ADAPTER.md) and [Needs evidence](V-ucie-1012.md) for this requirement.

## 설계 기록 · Link Capability 조회

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → `ucie/1012` → [검증 gap](V-ucie-1012.md)

## 판정할 조건

링크 구성 레지스터의 Format 6 지원 비트를 실제 호스트 경로로 읽어 광고값과 일치시킨다.

## 출처

HBF v0.7 · L1012

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 26

## 구현 기준선

`unknown` · 협상 비트 상수는 있다. Link Capability 레지스터에서 호스트가 읽는 경로는 미확인이다.

- [rtl/ucie/ucie_adapter_pkg.sv L181](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_pkg.sv#L181)

## 추적

[시험·증거·보류 사유](V-ucie-1012.md) → [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)

## 관련 신규 조건

[UCIE-DISC](IP-UCIE-DISC.md) · [UCIE-ENUM](IP-UCIE-ENUM.md)
