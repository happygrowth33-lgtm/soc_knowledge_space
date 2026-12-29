# Preserve AXI identifiers and credits

**Micro Architecture Planning** · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md)

`IP-UCIE-AXI` · [Guide](../guide.md) · [Design status](../../index.html)

Exercise the 8 SYNC bits, 9 USER bits and 14 ID bits where the HBF profile uses them. Check for lost data, duplicate responses and credit overruns.

**Original review note** · We need an HBF encoder and decoder plus a partner built by an independent team.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-AXI)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → IP-UCIE-AXI → [V-UCIE-AXI](V-UCIE-AXI.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_link_dev](PNR-hbf_link_dev.md) · [npu_link_host](PNR-npu_link_host.md)

## Source and acceptance

[UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [AoU 0.8 p.62](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=62) · [AoU 0.8 p.67](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=67) · [AoU 0.8 p.75](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=75)

Review the [subsystem test](SS-STREAM.md) and [Blocked](V-UCIE-AXI.md) for this requirement.

## 설계 기록 · 다중 포트 AXI 식별과 크레딧

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → UCIE-AXI → [차단](V-UCIE-AXI.md)

**신규 설계 조건 · 검토 초안**

AoU HBF 표의 해당 메시지마다 SYNC 8비트, USER 9비트, ID 14비트와 응답 포트를 보존하고 크레딧을 초과하지 않는다.

## 근거와 적용 판본

[UCIe §2.4.4 · p.57](UCIe-2.md) · [HBF p.78](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · [AOU p.62](https://www.openchipletatlas.org/specifications/aou/0.8) · [AOU p.67](https://www.openchipletatlas.org/specifications/aou/0.8) · [AOU p.75](https://www.openchipletatlas.org/specifications/aou/0.8)

## 기존 설계와의 관계

[ucie/1314](IP-ucie-1314.md) · [ucie/3357](IP-ucie-3357.md) · [ucie/3360](IP-ucie-3360.md) · [ucie/3366.2](IP-ucie-3366.2.md) · [ucie/3366.3](IP-ucie-3366.3.md) · [ucie/3366.4](IP-ucie-3366.4.md)

검토할 코드 · [rtl/link/hbf_link_rx.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/link/hbf_link_rx.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-AXI.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md)
