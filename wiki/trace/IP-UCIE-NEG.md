# Agree on Streaming Format 6

**Micro Architecture Planning** · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md)

`IP-UCIE-NEG` · [Guide](../guide.md) · [Design status](../../index.html)

Both partners must select the same 256-byte format with optional bytes. Do not start traffic when the partners cannot agree.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-NEG)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → IP-UCIE-NEG → [V-UCIE-NEG](V-UCIE-NEG.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_link_dev](PNR-hbf_link_dev.md) · [npu_link_host](PNR-npu_link_host.md)

## Source and acceptance

[UCIe 3.0 §2.0 · PDF p.51](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §2.4 · PDF p.56](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.0 · PDF p.58](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.2.1 · PDF p.62](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.2.1.1 · PDF p.62](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.2.1.2 · PDF p.63](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.4 · PDF p.85](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Review the [subsystem test](SS-STREAM.md) and [Test planned](V-UCIE-NEG.md) for this requirement.

## 설계 기록 · Streaming과 Format 6의 양단 협상

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-STREAM](SS-STREAM.md) → UCIE-NEG → [시험 예정](V-UCIE-NEG.md)

**신규 설계 조건 · 검토 초안**

두 상대가 독립적으로 Streaming과 선택 바이트를 사용하는 256 B Format 6을 광고한다. 공통 형식이 없으면 거래를 열지 않는다.

## 근거와 적용 판본

[UCIe §2.0 · p.51–52](UCIe-2.md) · [UCIe §2.4 · p.56](UCIe-2.md) · [UCIe §2.4.4 · p.57](UCIe-2.md) · [UCIe §3.0 · p.58–59](UCIe-3.md) · [UCIe §3.2.1 · p.62](UCIe-3.md) · [UCIe §3.2.1.1 · p.62–63](UCIe-3.md) · [UCIe §3.2.1.2 · p.63–70](UCIe-3.md) · [UCIe §3.4 · p.85–88](UCIe-3.md) · [HBF p.26](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[ucie/995](IP-ucie-995.md) · [ucie/1004](IP-ucie-1004.md)

검토할 코드 · [rtl/ucie/ucie_adapter_sb.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter_sb.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-NEG.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md)
