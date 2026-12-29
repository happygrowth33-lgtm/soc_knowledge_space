# Start the HBF profile with a Sync message

**Micro Architecture Planning** · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md)

`IP-UCIE-AOU` · [Guide](../guide.md) · [Design status](../../index.html)

Check profile ID 1, revision 0 and options 0 before exchanging Sync. The current link selects Basic Profile 0, so an independent HBF exchange is still pending.

**Original review note** · The current link selects the Basic Profile. The HBF profile in Appendix D is still under development.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-AOU)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → IP-UCIE-AOU → [V-UCIE-AOU](V-UCIE-AOU.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_link_dev](PNR-hbf_link_dev.md) · [npu_link_host](PNR-npu_link_host.md)

## Source and acceptance

[UCIe 3.0 §2.4 · PDF p.56](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.2.1.3 · PDF p.70](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [AoU 0.8 p.61](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=61) · [AoU 0.8 p.67](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=67)

Review the [subsystem test](SS-STREAM.md) and [Blocked](V-UCIE-AOU.md) for this requirement.

## 설계 기록 · AoU HBF Profile 선택과 Sync

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → UCIE-AOU → [차단](V-UCIE-AOU.md)

**신규 설계 조건 · 검토 초안**

ProfileID 1, Rev 0, Opt 0의 합의와 초기 Sync를 확인한다. Basic Profile 0을 HBF로 보고하지 않는다.

## 근거와 적용 판본

[UCIe §2.4 · p.56](UCIe-2.md) · [UCIe §3.2.1.3 · p.70–71](UCIe-3.md) · [HBF p.78](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · [AOU p.61](https://www.openchipletatlas.org/specifications/aou/0.8) · [AOU p.67](https://www.openchipletatlas.org/specifications/aou/0.8)

## 기존 설계와의 관계

[ucie/3366.1](IP-ucie-3366.1.md) · [ucie/995](IP-ucie-995.md)

검토할 코드 · [rtl/link/hbf_link_cfg.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/link/hbf_link_cfg.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-AOU.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md)
