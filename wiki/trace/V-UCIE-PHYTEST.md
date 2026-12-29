# Run physical compliance tests on the chosen package

**Micro Architecture Planning** · [MA-PROPOSED-COMPLY · Link compliance plan](../microarchitecture/MA-PROPOSED-COMPLY.md)

`V-UCIE-PHYTEST` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare injected faults with measured results across speeds and lanes. Exit test mode and verify the first normal transaction.

**Original review note** · We need a physical PHY, a reference die and calibrated instruments.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-PHYTEST)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-COMPLY](SS-COMPLY.md) → [IP-UCIE-PHYTEST](IP-UCIE-PHYTEST.md) → V-UCIE-PHYTEST

## Source and evidence

[UCIe 3.0 §9.5.3.36 · PDF p.501](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.37 · PDF p.503](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.3 · PDF p.508](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.5 · PDF p.514](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.5.1 · PDF p.514](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.5.2 · PDF p.516](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.5.3 · PDF p.517](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.5.4 · PDF p.518](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.5.5 · PDF p.518](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §11.3 · PDF p.581](https://www.uciexpress.org/3-0-spec-download)

Integration test · [Compliance testing](SS-COMPLY.md)

### Physical targets

[phy](PNR-phy.md) · External review<br>[package](PNR-package.md) · External review

## 설계 기록 · 독립 PHY 적합성 시험

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-COMPLY](SS-COMPLY.md) → [UCIE-PHYTEST](IP-UCIE-PHYTEST.md) → V-UCIE-PHYTEST

**신규 검증 · 차단**

실제 PHY와 Golden Die, 교정된 계측 환경이 필요하다.

## 시험과 합격 기준

속도·레인 조합별로 예상 주입 수와 계측값을 비교하고 시험 종료 후 첫 거래를 다시 확인한다.

## 기존 시험을 조사할 출발점

[need/phy](V-hbf-phy.md) · [need/test_ports](V-hbf-test_ports.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[phy · external](PNR-phy.md) / [package · external](PNR-package.md)

[상태 해석](../method.md)
