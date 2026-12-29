# Keep sideband traffic moving

**Micro Architecture Planning** · [MA-PROPOSED-SB · Sideband transaction control](../microarchitecture/MA-PROPOSED-SB.md)

`IP-UCIE-SBCREDIT` · [Guide](../guide.md) · [Design status](../../index.html)

Exhaust credits, stall the partner and resume traffic. Check for missing replies, negative credits and a link that never recovers.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-SBCREDIT)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-SB](SS-SB.md) → IP-UCIE-SBCREDIT → [V-UCIE-SBCREDIT](V-UCIE-SBCREDIT.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_sbreg_host](PNR-hbf_sbreg_host.md)

## Source and acceptance

[UCIe 3.0 §7.1.3 · PDF p.297](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.3.1 · PDF p.298](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.3.2 · PDF p.298](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.3.3 · PDF p.298](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.4 · PDF p.302](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-SB.md) and [Test planned](V-UCIE-SBCREDIT.md) for this requirement.

## 설계 기록 · 사이드밴드 진행·무결성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-SB](SS-SB.md) → UCIE-SBCREDIT → [시험 예정](V-UCIE-SBCREDIT.md)

**신규 설계 조건 · 검토 초안**

FDI·RDI와 다이 사이 각 구간의 흐름 제어, 무결성 확인, 요청과 응답의 진행 조건을 분리해 검사한다.

## 근거와 적용 판본

[UCIe §7.1.3 · p.297](UCIe-7.md) · [UCIe §7.1.3.1 · p.298](UCIe-7.md) · [UCIe §7.1.3.2 · p.298](UCIe-7.md) · [UCIe §7.1.3.3 · p.298–301](UCIe-7.md) · [UCIe §7.1.4 · p.302](UCIe-7.md)

## 기존 설계와의 관계

[need/sideband](IP-hbf-sideband.md) · [ucie/1004](IP-ucie-1004.md)

검토할 코드 · [rtl/hbf/hbf_sbreg_host.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_sbreg_host.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-SBCREDIT.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_sbreg_host · not_run](PNR-hbf_sbreg_host.md)
