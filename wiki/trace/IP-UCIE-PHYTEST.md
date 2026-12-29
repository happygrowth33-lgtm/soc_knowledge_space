# Run physical compliance tests on the chosen package

**Micro Architecture Planning** · [MA-PROPOSED-COMPLY · Link compliance plan](../microarchitecture/MA-PROPOSED-COMPLY.md)

`IP-UCIE-PHYTEST` · [Guide](../guide.md) · [Design status](../../index.html)

Compare injected faults with measured results across speeds and lanes. Exit test mode and verify the first normal transaction.

**Original review note** · We need a physical PHY, a reference die and calibrated instruments.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-PHYTEST)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-COMPLY](SS-COMPLY.md) → IP-UCIE-PHYTEST → [V-UCIE-PHYTEST](V-UCIE-PHYTEST.md)

Physical design · [phy](PNR-phy.md) · [package](PNR-package.md)

## Source and acceptance

[UCIe 3.0 §9.5.3.36 · PDF p.501](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.37 · PDF p.503](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.3 · PDF p.508](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.5 · PDF p.514](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.5.1 · PDF p.514](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.5.2 · PDF p.516](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.5.3 · PDF p.517](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.5.4 · PDF p.518](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.5.5 · PDF p.518](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §11.3 · PDF p.581](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-COMPLY.md) and [Blocked](V-UCIE-PHYTEST.md) for this requirement.

## 설계 기록 · 독립 PHY 적합성 시험

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-COMPLY](SS-COMPLY.md) → UCIE-PHYTEST → [차단](V-UCIE-PHYTEST.md)

**신규 설계 조건 · 검토 초안**

선택 패키지와 속도에서 PHY 시험 진입·패턴·오류 계수·종료를 독립 상대와 시험하고 정상 모드로 복구한다.

## 근거와 적용 판본

[UCIe §9.5.3.36 · p.501–502](UCIe-9.md) · [UCIe §9.5.3.37 · p.503](UCIe-9.md) · [UCIe §9.5.4.3 · p.508](UCIe-9.md) · [UCIe §9.5.4.5 · p.514](UCIe-9.md) · [UCIe §9.5.4.5.1 · p.514–515](UCIe-9.md) · [UCIe §9.5.4.5.2 · p.516–517](UCIe-9.md) · [UCIe §9.5.4.5.3 · p.517](UCIe-9.md) · [UCIe §9.5.4.5.4 · p.518](UCIe-9.md) · [UCIe §9.5.4.5.5 · p.518](UCIe-9.md) · [UCIe §11.3 · p.581](UCIe-11.md)

## 기존 설계와의 관계

[need/phy](IP-hbf-phy.md) · [need/test_ports](IP-hbf-test_ports.md)

검토할 코드 · [rtl/ucie/ucie_logphy.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_logphy.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-PHYTEST.md) → [phy · external](PNR-phy.md) / [package · external](PNR-package.md)
