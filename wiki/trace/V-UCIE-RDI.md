# Start transfers only when the PHY is ready

**Micro Architecture Planning** · [MA-PROPOSED-IFACE · UCIe boundary handshakes](../microarchitecture/MA-PROPOSED-IFACE.md)

`V-UCIE-RDI` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Vary reset timing, wake requests and clock acknowledgements. Count one transfer at each valid RDI handshake.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-RDI)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → [IP-UCIE-RDI](IP-UCIE-RDI.md) → V-UCIE-RDI

## Source and evidence

[UCIe 3.0 §10.1 · PDF p.521](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.1 · PDF p.529](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.2 · PDF p.529](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.3 · PDF p.530](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.3.1 · PDF p.530](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.3.2 · PDF p.530](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.4 · PDF p.532](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.5 · PDF p.533](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.6 · PDF p.534](https://www.uciexpress.org/3-0-spec-download)

Integration test · [FDI and RDI](SS-IFACE.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[phy](PNR-phy.md) · External review

## 설계 기록 · RDI 리셋·클록·데이터 전송

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-IFACE](SS-IFACE.md) → [UCIE-RDI](IP-UCIE-RDI.md) → V-UCIE-RDI

**신규 검증 · 시험 예정**

PHY 모델과 실물 테스트의 타이밍 범위를 분리한다.

## 시험과 합격 기준

리셋 위상, wake와 클록 요청·승인 지연, 데이터 준비와 상태 변화를 교차하고 승인 경계마다 한 번만 전송되는지 대조한다.

## 기존 시험을 조사할 출발점

[ucie/1064](V-ucie-1064.md) · [need/phy](V-hbf-phy.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [phy · external](PNR-phy.md)

[상태 해석](../method.md)
