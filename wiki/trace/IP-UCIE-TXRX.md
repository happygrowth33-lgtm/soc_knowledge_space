# Measure signal margin at 32 GT/s

**Micro Architecture Planning** · [MA-PROPOSED-SI · Physical lane margins](../microarchitecture/MA-PROPOSED-SI.md)

`IP-UCIE-TXRX` · [Guide](../guide.md) · [Design status](../../index.html)

At the specified minimum swing with equalization enabled, test each lane against the 40 mV by 0.65 UI eye mask across operating corners.

**Original review note** · We need an analog PHY model and physical measurements.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-TXRX)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → IP-UCIE-TXRX → [V-UCIE-TXRX](V-UCIE-TXRX.md)

Physical design · [phy](PNR-phy.md) · [package](PNR-package.md)

## Source and acceptance

[UCIe 3.0 §5.1.1 · PDF p.184](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.3 · PDF p.190](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.3.1 · PDF p.191](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.3.2 · PDF p.191](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.3.3 · PDF p.193](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.4 · PDF p.195](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.4.1 · PDF p.196](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.4.3 · PDF p.197](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.4.4 · PDF p.200](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.7 · PDF p.205](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.7.2 · PDF p.209](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27)

Review the [subsystem test](SS-SI.md) and [Blocked](V-UCIE-TXRX.md) for this requirement.

## 설계 기록 · 전기 송수신과 등화

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → UCIE-TXRX → [차단](V-UCIE-TXRX.md)

**신규 설계 조건 · 검토 초안**

32 GT/s 속도 행에 맞는 Tx·Rx·종단·등화 한계를 PVT 코너별로 적용한다. 48·64 GT/s 설정을 겸용하지 않는다.

## 근거와 적용 판본

[UCIe §5.1.1 · p.184–185](UCIe-5.md) · [UCIe §5.3 · p.190](UCIe-5.md) · [UCIe §5.3.1 · p.191](UCIe-5.md) · [UCIe §5.3.2 · p.191–192](UCIe-5.md) · [UCIe §5.3.3 · p.193–194](UCIe-5.md) · [UCIe §5.4 · p.195](UCIe-5.md) · [UCIe §5.4.1 · p.196](UCIe-5.md) · [UCIe §5.4.3 · p.197–199](UCIe-5.md) · [UCIe §5.4.4 · p.200–201](UCIe-5.md) · [UCIe §5.7 · p.205–208](UCIe-5.md) · [UCIe §5.7.2 · p.209–210](UCIe-5.md) · [HBF p.27](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[need/phy](IP-hbf-phy.md)

검토할 코드 · [rtl/ucie/ucie_logphy.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_logphy.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-TXRX.md) → [phy · external](PNR-phy.md) / [package · external](PNR-package.md)
