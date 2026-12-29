# Agree on the replacement lanes

`V-UCIE-REPAIR` · [Guide](../guide.md) · [Design status](../../index.html)

Break data, clock, track and valid wires. Both partners must choose the same replacements and report a fault when they run out of spares.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-REPAIR)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → [IP-UCIE-REPAIR](IP-UCIE-REPAIR.md) → V-UCIE-REPAIR

Physical design · [phy](PNR-phy.md) · [package](PNR-package.md)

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
