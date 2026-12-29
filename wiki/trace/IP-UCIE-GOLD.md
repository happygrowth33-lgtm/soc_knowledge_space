# Test the adapter against an independent partner

**Micro Architecture Planning** · [MA-PROPOSED-COMPLY · Link compliance plan](../microarchitecture/MA-PROPOSED-COMPLY.md)

`IP-UCIE-GOLD` · [Guide](../guide.md) · [Design status](../../index.html)

Run normal, error and recovery traffic in both directions. Separate adapter compliance from the HBF protocol tests above it.

**Original review note** · Loopback and the KV260 exercise one implementation. The compliance test needs an independent reference die.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-GOLD)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-COMPLY](SS-COMPLY.md) → IP-UCIE-GOLD → [V-UCIE-GOLD](V-UCIE-GOLD.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [system](PNR-system.md)

## Source and acceptance

[UCIe 3.0 §9.5.4 · PDF p.507](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.1 · PDF p.507](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.2 · PDF p.508](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.4 · PDF p.509](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.4.1 · PDF p.509](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.4.2 · PDF p.509](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.4.3 · PDF p.511](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.4.4 · PDF p.512](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.4.6 · PDF p.513](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §11.0 · PDF p.579](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §11.1 · PDF p.580](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §11.2 · PDF p.580](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-COMPLY.md) and [Blocked](V-UCIE-GOLD.md) for this requirement.

## 설계 기록 · 독립 상대와 어댑터 준수 시험

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-COMPLY](SS-COMPLY.md) → UCIE-GOLD → [차단](V-UCIE-GOLD.md)

**신규 설계 조건 · 검토 초안**

DUT 설정과 독립 상대의 능력표를 고정하고 플릿·링크 상태·재전송 오류 주입 결과를 기록한다.

## 근거와 적용 판본

[UCIe §9.5.4 · p.507](UCIe-9.md) · [UCIe §9.5.4.1 · p.507](UCIe-9.md) · [UCIe §9.5.4.2 · p.508](UCIe-9.md) · [UCIe §9.5.4.4 · p.509](UCIe-9.md) · [UCIe §9.5.4.4.1 · p.509](UCIe-9.md) · [UCIe §9.5.4.4.2 · p.509–510](UCIe-9.md) · [UCIe §9.5.4.4.3 · p.511](UCIe-9.md) · [UCIe §9.5.4.4.4 · p.512](UCIe-9.md) · [UCIe §9.5.4.4.6 · p.513](UCIe-9.md) · [UCIe §11.0 · p.579–580](UCIe-11.md) · [UCIe §11.1 · p.580](UCIe-11.md) · [UCIe §11.2 · p.580–581](UCIe-11.md)

## 기존 설계와의 관계

[ucie/1014](IP-ucie-1014.md) · [ucie/999_2](IP-ucie-999_2.md) · [ucie/3366.1](IP-ucie-3366.1.md)

검토할 코드 · [rtl/ucie/ucie_adapter_wrap.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter_wrap.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

FW 관측점 · [NLINK](../fw/registers.md#nlink)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-GOLD.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [system · external](PNR-system.md)
