# Agree on the replacement lanes

**Micro Architecture Planning** · [MA-PROPOSED-TRAIN · Lane training and repair](../microarchitecture/MA-PROPOSED-TRAIN.md)

`V-UCIE-REPAIR` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Break data, clock, track and valid wires. Both partners must choose the same replacements and report a fault when they run out of spares.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-REPAIR)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → [IP-UCIE-REPAIR](IP-UCIE-REPAIR.md) → V-UCIE-REPAIR

## Source and evidence

[UCIe 3.0 §4.3 · PDF p.107](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.3.1 · PDF p.107](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.3.2 · PDF p.109](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.3.3 · PDF p.109](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.3.3.1 · PDF p.109](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.3.3.2 · PDF p.111](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.3.3.3 · PDF p.113](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.3.3.3.1 · PDF p.113](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.3.3.4 · PDF p.114](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.3.3.4.1 · PDF p.114](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.3.4 · PDF p.115](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.3.5 · PDF p.116](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.3.6 · PDF p.118](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.3 · PDF p.136](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.3.1 · PDF p.137](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.3.2 · PDF p.146](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.3.3 · PDF p.146](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.3.4 · PDF p.149](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.3.5 · PDF p.151](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.3.6 · PDF p.153](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.9 · PDF p.249](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.9.1 · PDF p.249](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.30 · PDF p.499](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.38 · PDF p.503](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.39 · PDF p.504](https://www.uciexpress.org/3-0-spec-download)

Integration test · [Link training](SS-TRAIN.md)

### Physical targets

[phy](PNR-phy.md) · External review<br>[package](PNR-package.md) · External review

## 설계 기록 · 메인밴드 초기화와 레인 수리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → [UCIE-REPAIR](IP-UCIE-REPAIR.md) → V-UCIE-REPAIR

**신규 검증 · 시험 예정**

UCIe 레인과 NAND TSV 수리는 독립 시험이다.

## 시험과 합격 기준

단일·이중 결함, 반전과 예비 초과를 주입한다. 수리 범위 내 전수 패턴 일치, 범위 초과 시 오류 보고를 확인한다.

## 기존 시험을 조사할 출발점

[need/phy](V-hbf-phy.md) · [ucie/971](V-ucie-971.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[phy · external](PNR-phy.md) / [package · external](PNR-package.md)

[상태 해석](../method.md)
