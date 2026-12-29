# Decline configurations this design does not support

`IP-UCIE-SCOPE` · [Guide](../guide.md) · [Design status](../../index.html)

Offer only incompatible modes such as x32 or PCIe-only traffic. The HBF link must never advertise a false match or start a transfer.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-SCOPE)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-COMPLY](SS-COMPLY.md) → IP-UCIE-SCOPE → [V-UCIE-SCOPE](V-UCIE-SCOPE.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [optional](PNR-optional.md)

## 설계 기록 · 비채택 구성의 광고 차단

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-COMPLY](SS-COMPLY.md) → UCIE-SCOPE → [시험 예정](V-UCIE-SCOPE.md)

**신규 설계 조건 · 검토 초안**

단일 x64 HBF 구성에서 멀티모듈·리타이머·별도 프로토콜·UCIe-3D·AIB를 암묵적으로 지원하지 않는다. 새 기능은 별도 프로파일에서 검토한다.

## 근거와 적용 판본

[UCIe §1.2.2 · p.45–46](UCIe-1.md) · [UCIe §1.2.3 · p.46–47](UCIe-1.md) · [UCIe §1.3 · p.47–48](UCIe-1.md) · [UCIe §2.1 · p.53](UCIe-2.md) · [UCIe §2.2 · p.54](UCIe-2.md) · [UCIe §2.3 · p.55](UCIe-2.md) · [UCIe §3.1 · p.59–61](UCIe-3.md) · [UCIe §4.5.2 · p.130](UCIe-4.md) · [UCIe §4.7 · p.175](UCIe-4.md) · [UCIe §5.7.2.4 · p.228–231](UCIe-5.md) · [UCIe §6.0 · p.258](UCIe-6.md) · [UCIe §10.2.4.1 · p.550–551](UCIe-10.md) · [UCIe §A · p.582](UCIe-A.md) · [UCIe §B · p.585](UCIe-B.md)

## 기존 설계와의 관계

[ucie/995](IP-ucie-995.md) · [need/phy](IP-hbf-phy.md)

검토할 코드 · [rtl/ucie/ucie_adapter_sb.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter_sb.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-SCOPE.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [optional · unallocated](PNR-optional.md)
