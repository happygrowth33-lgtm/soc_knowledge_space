# Agree on the same streaming format

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md) · [MA-PROFILE · HBF streaming profile](../microarchitecture/MA-PROFILE.md)

`IP-ucie-995` · [Guide](../guide.md) · [Design status](../../index.html)

Both partners must advertise and select Streaming Format 6 before exchanging HBF traffic.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/995)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → IP-ucie-995 → [V-ucie-995](V-ucie-995.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md)

## Source and acceptance

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Review the [subsystem test](SS-ADAPTER.md) and [Passed](V-ucie-995.md) for this requirement.

## 설계 기록 · Streaming·Format 6 협상

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → `ucie/995` → [검증 pass](V-ucie-995.md)

## 판정할 조건

양단이 Streaming과 Format 6을 협상하고 필수 기능 없는 상대와는 LinkError로 종료해야 한다.

## 출처

HBF v0.7 · L995

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 26

## 관련 설계 노트

- [Format 6 헤더·CRC와 무표시 유실 재현](../link.md) · UCIE p. 80, 82, 92, 93

## 구현 기준선

`full` · STREAMING·STACK0·RETRY·FORMAT6 능력 비트를 요구한다. 비트 정의의 외부 표준 대조는 별도다.

- [rtl/ucie/ucie_adapter_lsm.sv L252](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L252)
- [rtl/ucie/ucie_adapter_pkg.sv L178](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_pkg.sv#L178)
- [rtl/ucie/ucie_adapter_pkg.sv L182](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_pkg.sv#L182)

## 추적

[시험·증거·보류 사유](V-ucie-995.md) → [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)

## 관련 신규 조건

[UCIE-NEG](IP-UCIE-NEG.md) · [UCIE-AOU](IP-UCIE-AOU.md) · [UCIE-DISC](IP-UCIE-DISC.md) · [UCIE-SCOPE](IP-UCIE-SCOPE.md)
