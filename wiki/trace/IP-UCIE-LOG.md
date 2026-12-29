# Save the cause before clearing an interrupt

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW · Link discovery and management](../microarchitecture/MA-PROPOSED-LINKFW.md)

`IP-UCIE-LOG` · [Guide](../guide.md) · [Design status](../../index.html)

Capture the channel, timestamp, header and PHY error details. Check simultaneous interrupts, masked events and counter rollover.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-LOG)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → IP-UCIE-LOG → [V-UCIE-LOG](V-UCIE-LOG.md)

Physical design · [npu_link_host](PNR-npu_link_host.md) · [software](PNR-software.md)

## Source and acceptance

[UCIe 3.0 §9.5.3.2 · PDF p.482](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.3 · PDF p.483](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.4 · PDF p.484](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.5 · PDF p.484](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.6 · PDF p.485](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.7 · PDF p.485](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.8 · PDF p.486](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.34 · PDF p.500](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.35 · PDF p.501](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.6 · PDF p.519](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-LINKFW.md) and [Test planned](V-UCIE-LOG.md) for this requirement.

## 설계 기록 · 오류 분류·원인 보존과 IRQ

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → UCIE-LOG → [시험 예정](V-UCIE-LOG.md)

**신규 설계 조건 · 검토 초안**

정정·미정정 상태, 마스크, 심각도, 헤더와 PHY 오류 원인을 지우기 전에 채널·시간과 함께 보존한다.

## 근거와 적용 판본

[UCIe §9.5.3.2 · p.482–483](UCIe-9.md) · [UCIe §9.5.3.3 · p.483](UCIe-9.md) · [UCIe §9.5.3.4 · p.484](UCIe-9.md) · [UCIe §9.5.3.5 · p.484](UCIe-9.md) · [UCIe §9.5.3.6 · p.485](UCIe-9.md) · [UCIe §9.5.3.7 · p.485](UCIe-9.md) · [UCIe §9.5.3.8 · p.486–487](UCIe-9.md) · [UCIe §9.5.3.34 · p.500](UCIe-9.md) · [UCIe §9.5.3.35 · p.501](UCIe-9.md) · [UCIe §9.6 · p.519](UCIe-9.md)

## 기존 설계와의 관계

[need/admin_ucie](IP-hbf-admin_ucie.md) · [need/irq](IP-hbf-irq.md)

검토할 코드 · [rtl/link/npu_link_csr.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/link/npu_link_csr.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

FW 관측점 · [ISTAT](../fw/registers.md#istat) · [IMASK](../fw/registers.md#imask) · [NLINK](../fw/registers.md#nlink) · [NERR](../fw/registers.md#nerr) · [NLOST](../fw/registers.md#nlost) · [TIME](../fw/registers.md#time)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-LOG.md) → [npu_link_host · not_run](PNR-npu_link_host.md) / [software · not_applicable](PNR-software.md)
