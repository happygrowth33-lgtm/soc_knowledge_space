# Hold the first request until the link is ready

**Micro Architecture Planning** · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md)

`IP-UCIE-GATE` · [Guide](../guide.md) · [Design status](../../index.html)

Delay each startup stage in turn. Check for early acceptance, missing responses and duplicate completions at the first transfer.

**Original review note** · The baseline still has an early request issue. Repeat that scenario after the startup fix.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-GATE)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → IP-UCIE-GATE → [V-UCIE-GATE](V-UCIE-GATE.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_link_dev](PNR-hbf_link_dev.md) · [npu_link_host](PNR-npu_link_host.md)

## Source and acceptance

[UCIe 3.0 §3.2 · PDF p.62](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.2.1.3 · PDF p.70](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.8 · PDF p.553](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.28](../../raw/hbf.pdf#page=28)

Review the [subsystem test](SS-STREAM.md) and [Blocked](V-UCIE-GATE.md) for this requirement.

## 29 December engineering test

**Partial** · Delayed the host side for 100, 500, 1,500 and 3,000 ns on each of two channels in two configurations. All 16 pending reads completed once. No handshake occurred during the hold.

**Still open** · The bench queues demand before the link is up. It does not force ARVALID into an inactive slice. Test each training stage and independent transmitter timing.

[Run evidence](../../runs/2026-12-29-retry/README.md#startup) · [All follow-ups](../retests.md)

## 설계 기록 · 링크 기동과 첫 거래 경계

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → UCIE-GATE → [차단](V-UCIE-GATE.md)

**신규 설계 조건 · 검토 초안**

사이드밴드, PHY 훈련, 어댑터 교환과 프로토콜 준비의 선후관계를 지킨다. 양쪽 준비가 끝나기 전 첫 요청을 소비하지 않는다.

## 근거와 적용 판본

[UCIe §3.2 · p.62](UCIe-3.md) · [UCIe §3.2.1.3 · p.70–71](UCIe-3.md) · [UCIe §10.2.8 · p.553–554](UCIe-10.md) · [HBF p.28](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[ucie/1064](IP-ucie-1064.md) · [need/power_up](IP-hbf-power_up.md)

검토할 코드 · [rtl/link/hbf_link_cfg.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/link/hbf_link_cfg.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

FW 관측점 · [BUCSTS](../fw/registers.md#bucsts) · [BUCR](../fw/registers.md#bucr)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-GATE.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md)
