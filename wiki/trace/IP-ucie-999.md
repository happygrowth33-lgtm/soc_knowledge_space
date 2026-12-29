# Keep a session intact during retraining

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md)

`IP-ucie-999` · [Guide](../guide.md) · [Design status](../../index.html)

Start retraining with traffic in flight. Check that each outstanding transaction completes once or reports an explicit failure.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/999)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → IP-ucie-999 → [V-ucie-999](V-ucie-999.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md)

## Source and acceptance

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Review the [subsystem test](SS-ADAPTER.md) and [Passed](V-ucie-999.md) for this requirement.

## 설계 기록 · 재훈련 중 세션 유지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → `ucie/999` → [검증 pass](V-ucie-999.md)

## 판정할 조건

전송 중 재훈련을 주입해 세션을 유지하고 수락한 모든 명령을 유실·중복 없이 완료한다.

## 출처

HBF v0.7 · L999

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 26

## 구현 기준선

`full` · 정지 확인 및 재훈련 상태 전이가 있다.

- [rtl/ucie/ucie_adapter_lsm.sv L283](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L283)
- [rtl/ucie/ucie_adapter_lsm.sv L289](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L289)

## 추적

[시험·증거·보류 사유](V-ucie-999.md) → [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)

## 관련 신규 조건

[UCIE-STATE](IP-UCIE-STATE.md) · [UCIE-STALL](IP-UCIE-STALL.md) · [UCIE-RECAL](IP-UCIE-RECAL.md)
