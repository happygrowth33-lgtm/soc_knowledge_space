# Put every byte back on the right lane

**Micro Architecture Planning** · [MA-PROPOSED-TRAIN · Lane training and repair](../microarchitecture/MA-PROPOSED-TRAIN.md)

`IP-UCIE-LANE` · [Guide](../guide.md) · [Design status](../../index.html)

Drive each lane separately and in bursts. Compare the recovered bytes and valid signal on both normal and reversed connections.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-LANE)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → IP-UCIE-LANE → [V-UCIE-LANE](V-UCIE-LANE.md)

Physical design · [phy](PNR-phy.md) · [package](PNR-package.md)

## Source and acceptance

[UCIe 3.0 §4.1 · PDF p.98](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.1.1 · PDF p.98](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.1.2 · PDF p.100](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.2 · PDF p.104](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.2.1 · PDF p.105](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.1 · PDF p.559](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27)

Review the [subsystem test](SS-TRAIN.md) and [Test planned](V-UCIE-LANE.md) for this requirement.

## 설계 기록 · 바이트·레인·Valid 정렬

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → UCIE-LANE → [시험 예정](V-UCIE-LANE.md)

**신규 설계 조건 · 검토 초안**

양방향 x64에서 바이트 순서와 Valid 프레이밍을 보존하고 반전된 연결의 레인 순서를 복원한다.

## 근거와 적용 판본

[UCIe §4.1 · p.98](UCIe-4.md) · [UCIe §4.1.1 · p.98–100](UCIe-4.md) · [UCIe §4.1.2 · p.100–101](UCIe-4.md) · [UCIe §4.2 · p.104–105](UCIe-4.md) · [UCIe §4.2.1 · p.105–106](UCIe-4.md) · [UCIe §10.3.1 · p.559–562](UCIe-10.md) · [HBF p.27](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[need/phy](IP-hbf-phy.md) · [ucie/1014](IP-ucie-1014.md)

검토할 코드 · [rtl/ucie/ucie_logphy_align.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_logphy_align.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-LANE.md) → [phy · external](PNR-phy.md) / [package · external](PNR-package.md)
