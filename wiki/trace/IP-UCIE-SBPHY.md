# Measure the sideband at the receiver

**Micro Architecture Planning** · [MA-PROPOSED-SI · Physical lane margins](../microarchitecture/MA-PROPOSED-SI.md)

`IP-UCIE-SBPHY` · [Guide](../guide.md) · [Design status](../../index.html)

At 800 MT/s, check at least 200 ps of setup and hold around the falling edge. Exercise permitted requests while the main clock is stopped.

**Original review note** · Confirm the package load and I/O cell specifications.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-SBPHY)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → IP-UCIE-SBPHY → [V-UCIE-SBPHY](V-UCIE-SBPHY.md)

Physical design · [phy](PNR-phy.md) · [package](PNR-package.md)

## Source and acceptance

[UCIe 3.0 §4.1.5 · PDF p.102](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.13 · PDF p.254](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.13.1 · PDF p.254](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.13.2 · PDF p.255](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.14 · PDF p.255](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27)

Review the [subsystem test](SS-SI.md) and [Blocked](V-UCIE-SBPHY.md) for this requirement.

## 설계 기록 · 사이드밴드 전기 경계

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → UCIE-SBPHY → [차단](V-UCIE-SBPHY.md)

**신규 설계 조건 · 검토 초안**

메인밴드 정지 중에도 지원되는 상태에서 측대역을 유지한다. 전기 파라미터와 채택한 오픈드레인 신호를 분리 검증한다.

## 근거와 적용 판본

[UCIe §4.1.5 · p.102](UCIe-4.md) · [UCIe §5.13 · p.254](UCIe-5.md) · [UCIe §5.13.1 · p.254–255](UCIe-5.md) · [UCIe §5.13.2 · p.255](UCIe-5.md) · [UCIe §5.14 · p.255–256](UCIe-5.md) · [HBF p.27](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[need/phy](IP-hbf-phy.md) · [need/sideband](IP-hbf-sideband.md)

검토할 코드 · [rtl/ucie/ucie_sideband_tx.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_sideband_tx.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-SBPHY.md) → [phy · external](PNR-phy.md) / [package · external](PNR-package.md)
