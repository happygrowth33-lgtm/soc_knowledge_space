# Wait until both ends are ready

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md) · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md)

`IP-ucie-1064` · [Guide](../guide.md) · [Design status](../../index.html)

Hold one partner in startup and send an early request. The link must neither accept it too soon nor leave it waiting forever.

**Original review note** · Startup sequencing blocked the original test. Repeat the early request with both partners and check that the request eventually completes.

**Baseline · Blocked** · [Open in the dashboard](../../index.html#req/ucie/1064)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → IP-ucie-1064 → [V-ucie-1064](V-ucie-1064.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_link_dev](PNR-hbf_link_dev.md)

## Source and acceptance

[HBF 0.7.0 p.28](../../raw/hbf.pdf#page=28)

Review the [subsystem test](SS-ADAPTER.md) and [Blocked](V-ucie-1064.md) for this requirement.

## 29 December engineering test

**Scenario passed** · Each link configuration completed 1,024 starts with both first-flit orderings. Both also served one pending read exactly once in each of eight delay cases.

**Still open** · The traffic generator respects local readiness. Check independently driven AXI requests and an external interoperable partner separately.

[Run evidence](../../runs/2026-12-29-retry/README.md#startup) · [All follow-ups](../retests.md)

## 설계 기록 · 기동 순서와 조기 요청

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → `ucie/1064` → [검증 blocked](V-ucie-1064.md)

## 판정할 조건

양단 기동 순서를 바꾸어 준비 전 전송이 없고 선행 요청이 유실되지 않음을 확인한다. 지정된 재현 시험 전부로 결함을 닫는다.

## 출처

HBF v0.7 · L1064

## 구현 기준선

`full` · Active와 프로파일 일치 이후 전송을 허용한다. 기동 교착 결함 own.1이 열려 있다.

- [rtl/link/hbf_link_cfg.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L132)
- [rtl/ucie/ucie_adapter_lsm.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L196)

## 추적

[시험·증거·보류 사유](V-ucie-1064.md) → [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md)

## FW 레지스터

[BUCR](../fw/registers.md#bucr)

## 관련 신규 조건

[UCIE-TOP](IP-UCIE-TOP.md) · [UCIE-GATE](IP-UCIE-GATE.md) · [UCIE-RDI](IP-UCIE-RDI.md) · [UCIE-FDI](IP-UCIE-FDI.md) · [UCIE-SBINIT](IP-UCIE-SBINIT.md) · [UCIE-TRAIN](IP-UCIE-TRAIN.md)
