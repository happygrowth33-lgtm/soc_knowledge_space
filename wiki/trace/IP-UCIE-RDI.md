# Start transfers only when the PHY is ready

**Micro Architecture Planning** · [MA-PROPOSED-IFACE · UCIe boundary handshakes](../microarchitecture/MA-PROPOSED-IFACE.md)

`IP-UCIE-RDI` · [Guide](../guide.md) · [Design status](../../index.html)

Vary reset timing, wake requests and clock acknowledgements. Count one transfer at each valid RDI handshake.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-RDI)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → IP-UCIE-RDI → [V-UCIE-RDI](V-UCIE-RDI.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [phy](PNR-phy.md)

## Source and acceptance

[UCIe 3.0 §10.1 · PDF p.521](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.1 · PDF p.529](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.2 · PDF p.529](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.3 · PDF p.530](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.3.1 · PDF p.530](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.3.2 · PDF p.530](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.4 · PDF p.532](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.5 · PDF p.533](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.6 · PDF p.534](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-IFACE.md) and [Test planned](V-UCIE-RDI.md) for this requirement.

## 설계 기록 · RDI 리셋·클록·데이터 전송

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → UCIE-RDI → [시험 예정](V-UCIE-RDI.md)

**신규 설계 조건 · 검토 초안**

PHY 준비와 RDI 상태 전이 이후에만 메인밴드 전송을 승인한다. 클록 게이트 해제와 유효 신호의 순서를 보장한다.

## 근거와 적용 판본

[UCIe §10.1 · p.521–529](UCIe-10.md) · [UCIe §10.1.1 · p.529](UCIe-10.md) · [UCIe §10.1.2 · p.529](UCIe-10.md) · [UCIe §10.1.3 · p.530](UCIe-10.md) · [UCIe §10.1.3.1 · p.530](UCIe-10.md) · [UCIe §10.1.3.2 · p.530–531](UCIe-10.md) · [UCIe §10.1.4 · p.532–533](UCIe-10.md) · [UCIe §10.1.5 · p.533](UCIe-10.md) · [UCIe §10.1.6 · p.534](UCIe-10.md)

## 기존 설계와의 관계

[ucie/1064](IP-ucie-1064.md) · [need/phy](IP-hbf-phy.md)

검토할 코드 · [rtl/ucie/ucie_adapter.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-RDI.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [phy · external](PNR-phy.md)
