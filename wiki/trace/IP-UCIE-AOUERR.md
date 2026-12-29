# Agree on the HBF error message

**Micro Architecture Planning** · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md)

`IP-UCIE-AOUERR` · [Guide](../guide.md) · [Design status](../../index.html)

Confirm the encoding with the other endpoint before assigning a reserved code. Each failed transaction must close exactly once.

**Original review note** · Appendix D of AoU 0.8 leaves the separate Error encoding unclear. Confirm the encoding before implementing it.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-AOUERR)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → IP-UCIE-AOUERR → [V-UCIE-AOUERR](V-UCIE-AOUERR.md)

Physical design · [hbf_link_dev](PNR-hbf_link_dev.md) · [npu_link_host](PNR-npu_link_host.md) · [missing](PNR-missing.md)

## Source and acceptance

[UCIe 3.0 §2.4 · PDF p.56](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §11.1 · PDF p.580](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [AoU 0.8 p.61](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=61) · [AoU 0.8 p.67](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=67)

Review the [subsystem test](SS-STREAM.md) and [Blocked](V-UCIE-AOUERR.md) for this requirement.

## 설계 기록 · AoU 오류 메시지 책임

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → UCIE-AOUERR → [차단](V-UCIE-AOUERR.md)

**신규 설계 조건 · 검토 초안**

HBF가 요구하는 Error 메시지의 인코딩과 전달·로그·거래 종료 조건을 확정한다. 미정 예약 코드를 임의 할당하지 않는다.

## 근거와 적용 판본

[UCIe §2.4 · p.56](UCIe-2.md) · [UCIe §11.1 · p.580](UCIe-11.md) · [HBF p.78](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · [AOU p.61](https://www.openchipletatlas.org/specifications/aou/0.8) · [AOU p.67](https://www.openchipletatlas.org/specifications/aou/0.8)

## 기존 설계와의 관계

[ucie/3366.5](IP-ucie-3366.5.md)

검토할 코드 · [rtl/link/hbf_link_cfg.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/link/hbf_link_cfg.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

FW 관측점 · [NERR](../fw/registers.md#nerr)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-AOUERR.md) → [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md) / [missing · unallocated](PNR-missing.md)
