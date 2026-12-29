# Handle a link partner that does not respond

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md)

`IP-ucie-1004` · [Guide](../guide.md) · [Design status](../../index.html)

Change which side advertises first, delay the reply and check the timeout and recovery behavior.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/1004)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → IP-ucie-1004 → [V-ucie-1004](V-ucie-1004.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md)

## Source and acceptance

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Review the [subsystem test](SS-ADAPTER.md) and [Passed](V-ucie-1004.md) for this requirement.

## 설계 기록 · 독립 협상과 무응답 처리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → `ucie/1004` → [검증 pass](V-ucie-1004.md)

## 판정할 조건

양쪽에서 독립 협상을 시작하고 손실·손상 메시지는 재시도하며 완전 무응답은 제한 시간 내 LinkError로 종료한다.

## 출처

HBF v0.7 · L1004

## 구현 기준선

`full` · 협상 메시지의 재전송과 무응답 종료 시간을 구분한다.

- [rtl/ucie/ucie_adapter_lsm.sv L168](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L168)
- [rtl/ucie/ucie_adapter_lsm.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L170)

## 추적

[시험·증거·보류 사유](V-ucie-1004.md) → [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)

## 관련 신규 조건

[UCIE-NEG](IP-UCIE-NEG.md) · [UCIE-VENDOR](IP-UCIE-VENDOR.md) · [UCIE-SBMSG](IP-UCIE-SBMSG.md) · [UCIE-SBCREDIT](IP-UCIE-SBCREDIT.md)
