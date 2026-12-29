# Find out what the link actually supports

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW · Link discovery and management](../microarchitecture/MA-PROPOSED-LINKFW.md)

`IP-UCIE-DISC` · [Guide](../guide.md) · [Design status](../../index.html)

Compare the reported link capability with the format both ends selected. Confirm how firmware reaches the standard registers from the local address map.

**Original review note** · Map the project registers to the standard Link Capability fields.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-DISC)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → IP-UCIE-DISC → [V-UCIE-DISC](V-UCIE-DISC.md)

Physical design · [npu_link_host](PNR-npu_link_host.md) · [software](PNR-software.md)

## Source and acceptance

[UCIe 3.0 §9.0 · PDF p.456](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.1 · PDF p.456](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.2 · PDF p.457](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.3 · PDF p.457](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5 · PDF p.462](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.1.4 · PDF p.466](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.1.6 · PDF p.470](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3 · PDF p.482](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.1 · PDF p.482](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.14 · PDF p.490](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.15 · PDF p.490](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.22 · PDF p.492](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.6 · PDF p.519](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Review the [subsystem test](SS-LINKFW.md) and [Blocked](V-UCIE-DISC.md) for this requirement.

## 설계 기록 · Streaming 소프트웨어 발견 경로

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → UCIE-DISC → [차단](V-UCIE-DISC.md)

**신규 설계 조건 · 검토 초안**

FW는 Streaming 전용 주소 공간과 PCIe 열거를 구분한다. Link Capability의 지원 형식, 활성 형식과 양단 결과를 확인한다.

## 근거와 적용 판본

[UCIe §9.0 · p.456](UCIe-9.md) · [UCIe §9.1 · p.456–457](UCIe-9.md) · [UCIe §9.2 · p.457](UCIe-9.md) · [UCIe §9.3 · p.457–458](UCIe-9.md) · [UCIe §9.5 · p.462](UCIe-9.md) · [UCIe §9.5.1.4 · p.466–467](UCIe-9.md) · [UCIe §9.5.1.6 · p.470–472](UCIe-9.md) · [UCIe §9.5.3 · p.482](UCIe-9.md) · [UCIe §9.5.3.1 · p.482](UCIe-9.md) · [UCIe §9.5.3.14 · p.490](UCIe-9.md) · [UCIe §9.5.3.15 · p.490](UCIe-9.md) · [UCIe §9.5.3.22 · p.492](UCIe-9.md) · [UCIe §9.6 · p.519](UCIe-9.md) · [HBF p.26](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[ucie/1012](IP-ucie-1012.md) · [ucie/995](IP-ucie-995.md)

검토할 코드 · [rtl/link/npu_link_csr.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/link/npu_link_csr.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

FW 관측점 · [BUCCAP](../fw/registers.md#buccap)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-DISC.md) → [npu_link_host · not_run](PNR-npu_link_host.md) / [software · not_applicable](PNR-software.md)
