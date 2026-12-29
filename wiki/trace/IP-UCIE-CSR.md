# Read link status before issuing a command

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW · Link discovery and management](../microarchitecture/MA-PROPOSED-LINKFW.md)

`IP-UCIE-CSR` · [Guide](../guide.md) · [Design status](../../index.html)

Check the channel connection at 0x8000. At 0x8004 distinguish ready, down, error, busy and the last response before using the data.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-CSR)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → IP-UCIE-CSR → [V-UCIE-CSR](V-UCIE-CSR.md)

Physical design · [npu_link_host](PNR-npu_link_host.md) · [software](PNR-software.md)

## Source and acceptance

[UCIe 3.0 §9.5.1.5 · PDF p.468](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.23 · PDF p.493](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.24 · PDF p.495](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.5 · PDF p.518](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.6 · PDF p.519](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3 · PDF p.564](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-LINKFW.md) and [Test planned](V-UCIE-CSR.md) for this requirement.

## 설계 기록 · 링크 제어와 원인 캡처

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-LINKFW](SS-LINKFW.md) → UCIE-CSR → [시험 예정](V-UCIE-CSR.md)

**신규 설계 조건 · 검토 초안**

FW는 채널 기준 0x8000의 연결 상태와 0x8004의 Ready·Down·Error, 전용 모드, busy, 응답을 분리해서 해석한다.

## 근거와 적용 판본

[UCIe §9.5.1.5 · p.468–470](UCIe-9.md) · [UCIe §9.5.3.23 · p.493–494](UCIe-9.md) · [UCIe §9.5.3.24 · p.495](UCIe-9.md) · [UCIe §9.5.5 · p.518](UCIe-9.md) · [UCIe §9.6 · p.519](UCIe-9.md) · [UCIe §10.3.3 · p.564–565](UCIe-10.md)

## 기존 설계와의 관계

[ucie/971](IP-ucie-971.md) · [need/sideband](IP-hbf-sideband.md)

검토할 코드 · [rtl/link/npu_link_csr.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/link/npu_link_csr.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

FW 관측점 · [BUCR](../fw/registers.md#bucr) · [BUCSTS](../fw/registers.md#bucsts)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-CSR.md) → [npu_link_host · not_run](PNR-npu_link_host.md) / [software · not_applicable](PNR-software.md)
