# Wait for the protocol receiver to be ready

**Micro Architecture Planning** · [MA-PROPOSED-IFACE · UCIe boundary handshakes](../microarchitecture/MA-PROPOSED-IFACE.md)

`IP-UCIE-FDI` · [Guide](../guide.md) · [Design status](../../index.html)

Delay the receiver handshake during startup. Demonstrate that the first flit reaches the protocol layer once and only after it can accept data.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-FDI)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → IP-UCIE-FDI → [V-UCIE-FDI](V-UCIE-FDI.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [hbf_base_die_fdi](PNR-hbf_base_die_fdi.md)

## Source and acceptance

[UCIe 3.0 §10.2 · PDF p.539](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.1 · PDF p.547](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.2 · PDF p.547](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.3 · PDF p.547](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.3.1 · PDF p.547](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.3.2 · PDF p.548](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.4 · PDF p.549](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.6 · PDF p.552](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.7 · PDF p.552](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.8 · PDF p.553](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-IFACE.md) and [Test planned](V-UCIE-FDI.md) for this requirement.

## 설계 기록 · FDI 기동과 수신 활성화

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → UCIE-FDI → [시험 예정](V-UCIE-FDI.md)

**신규 설계 조건 · 검토 초안**

FDI 준비와 Rx_active 요청·상태가 성립하기 전에 프로토콜 데이터가 수신 완료되지 않게 한다.

## 근거와 적용 판본

[UCIe §10.2 · p.539–546](UCIe-10.md) · [UCIe §10.2.1 · p.547](UCIe-10.md) · [UCIe §10.2.2 · p.547](UCIe-10.md) · [UCIe §10.2.3 · p.547](UCIe-10.md) · [UCIe §10.2.3.1 · p.547–548](UCIe-10.md) · [UCIe §10.2.3.2 · p.548–549](UCIe-10.md) · [UCIe §10.2.4 · p.549–550](UCIe-10.md) · [UCIe §10.2.6 · p.552](UCIe-10.md) · [UCIe §10.2.7 · p.552–553](UCIe-10.md) · [UCIe §10.2.8 · p.553–554](UCIe-10.md)

## 기존 설계와의 관계

[ucie/1064](IP-ucie-1064.md) · [ucie/1314](IP-ucie-1314.md)

검토할 코드 · [rtl/ucie/ucie_adapter.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-FDI.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md)
