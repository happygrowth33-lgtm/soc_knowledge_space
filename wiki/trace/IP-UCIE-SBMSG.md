# Reject malformed sideband messages

**Micro Architecture Planning** · [MA-PROPOSED-SB · Sideband transaction control](../microarchitecture/MA-PROPOSED-SB.md)

`IP-UCIE-SBMSG` · [Guide](../guide.md) · [Design status](../../index.html)

Vary the opcode, length, destination and payload. Invalid packets must leave control registers and link state unchanged.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-SBMSG)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-SB](SS-SB.md) → IP-UCIE-SBMSG → [V-UCIE-SBMSG](V-UCIE-SBMSG.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_sbreg](PNR-hbf_sbreg.md)

## Source and acceptance

[UCIe 3.0 §7.0 · PDF p.268](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1 · PDF p.268](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2 · PDF p.272](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2.2 · PDF p.275](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2.3 · PDF p.282](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.4 · PDF p.302](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27)

Review the [subsystem test](SS-SB.md) and [Test planned](V-UCIE-SBMSG.md) for this requirement.

## 설계 기록 · 데이터 유무별 사이드밴드 메시지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-SB](SS-SB.md) → UCIE-SBMSG → [시험 예정](V-UCIE-SBMSG.md)

**신규 설계 조건 · 검토 초안**

초기화·협상·관리 메시지의 opcode·길이·송수신자와 응답을 패킷 종류별로 검증한다.

## 근거와 적용 판본

[UCIe §7.0 · p.268](UCIe-7.md) · [UCIe §7.1 · p.268](UCIe-7.md) · [UCIe §7.1.2 · p.272](UCIe-7.md) · [UCIe §7.1.2.2 · p.275–282](UCIe-7.md) · [UCIe §7.1.2.3 · p.282–290](UCIe-7.md) · [UCIe §7.1.4 · p.302](UCIe-7.md) · [HBF p.27](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[need/sideband](IP-hbf-sideband.md) · [ucie/1004](IP-ucie-1004.md)

검토할 코드 · [rtl/ucie/ucie_adapter_sb.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter_sb.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-SBMSG.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_sbreg · not_run](PNR-hbf_sbreg.md)
