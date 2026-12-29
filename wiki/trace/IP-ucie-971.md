# Recover when either end of the link disconnects

**Micro Architecture Planning** · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md) · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md)

`IP-ucie-971` · [Guide](../guide.md) · [Design status](../../index.html)

Drop each end in turn. Both partners must report the disconnect and resume without accepting stale data.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/971)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → IP-ucie-971 → [V-ucie-971](V-ucie-971.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_link_dev](PNR-hbf_link_dev.md)

## Source and acceptance

[HBF 0.7.0 p.25](../../raw/hbf.pdf#page=25)

Review the [subsystem test](SS-ADAPTER.md) and [Passed](V-ucie-971.md) for this requirement.

## 설계 기록 · 양단 단절 보고와 복구

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → `ucie/971` → [검증 pass](V-ucie-971.md)

## 판정할 조건

링크 강제 단절 시 양쪽에 오류가 유지되고 리셋 후 이전 세션의 데이터·응답 없이 복귀해야 한다.

## 출처

HBF v0.7 · L971

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 25

## 구현 기준선

`full` · 링크 손실을 감지하고 ready를 내린다. 양단 상태 확인과 리셋이 필요하다.

- [rtl/link/hbf_link_cfg.sv L140](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L140)
- [rtl/ucie/ucie_adapter_lsm.sv L119](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L119)

## 추적

[시험·증거·보류 사유](V-ucie-971.md) → [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md)

## 관련 신규 조건

[UCIE-STATE](IP-UCIE-STATE.md) · [UCIE-REPAIR](IP-UCIE-REPAIR.md) · [UCIE-RECAL](IP-UCIE-RECAL.md) · [UCIE-CSR](IP-UCIE-CSR.md)
