# Agree on the replacement lanes

`IP-UCIE-REPAIR` · [Guide](../guide.md) · [Design status](../../index.html)

Break data, clock, track and valid wires. Both partners must choose the same replacements and report a fault when they run out of spares.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-REPAIR)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → IP-UCIE-REPAIR → [V-UCIE-REPAIR](V-UCIE-REPAIR.md)

Physical design · [phy](PNR-phy.md) · [package](PNR-package.md)

## 설계 기록 · 메인밴드 초기화와 레인 수리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → UCIE-REPAIR → [시험 예정](V-UCIE-REPAIR.md)

**신규 설계 조건 · 검토 초안**

양단 파라미터가 일치해야 한다. 데이터·Clock·Track·Valid 수리와 물리 반전을 반영한 매핑을 양단에서 대조한다.

## 근거와 적용 판본

[UCIe §4.3 · p.107](UCIe-4.md) · [UCIe §4.3.1 · p.107–108](UCIe-4.md) · [UCIe §4.3.2 · p.109](UCIe-4.md) · [UCIe §4.3.3 · p.109](UCIe-4.md) · [UCIe §4.3.3.1 · p.109–110](UCIe-4.md) · [UCIe §4.3.3.2 · p.111–112](UCIe-4.md) · [UCIe §4.3.3.3 · p.113](UCIe-4.md) · [UCIe §4.3.3.3.1 · p.113](UCIe-4.md) · [UCIe §4.3.3.4 · p.114](UCIe-4.md) · [UCIe §4.3.3.4.1 · p.114](UCIe-4.md) · [UCIe §4.3.4 · p.115–116](UCIe-4.md) · [UCIe §4.3.5 · p.116–118](UCIe-4.md) · [UCIe §4.3.6 · p.118](UCIe-4.md) · [UCIe §4.5.3.3 · p.136–137](UCIe-4.md) · [UCIe §4.5.3.3.1 · p.137–146](UCIe-4.md) · [UCIe §4.5.3.3.2 · p.146](UCIe-4.md) · [UCIe §4.5.3.3.3 · p.146–149](UCIe-4.md) · [UCIe §4.5.3.3.4 · p.149–151](UCIe-4.md) · [UCIe §4.5.3.3.5 · p.151–153](UCIe-4.md) · [UCIe §4.5.3.3.6 · p.153–155](UCIe-4.md) · [UCIe §5.9 · p.249](UCIe-5.md) · [UCIe §5.9.1 · p.249–250](UCIe-5.md) · [UCIe §9.5.3.30 · p.499](UCIe-9.md) · [UCIe §9.5.3.38 · p.503–504](UCIe-9.md) · [UCIe §9.5.3.39 · p.504–505](UCIe-9.md)

## 기존 설계와의 관계

[need/phy](IP-hbf-phy.md) · [ucie/971](IP-ucie-971.md)

검토할 코드 · [rtl/ucie/ucie_logphy_ltsm.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_logphy_ltsm.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-REPAIR.md) → [phy · external](PNR-phy.md) / [package · external](PNR-package.md)
