# Decline configurations this design does not support

**Micro Architecture Planning** · [MA-PROPOSED-COMPLY · Link compliance plan](../microarchitecture/MA-PROPOSED-COMPLY.md)

`V-UCIE-SCOPE` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Offer only incompatible modes such as x32 or PCIe-only traffic. The HBF link must never advertise a false match or start a transfer.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-SCOPE)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-COMPLY](SS-COMPLY.md) → [IP-UCIE-SCOPE](IP-UCIE-SCOPE.md) → V-UCIE-SCOPE

## Source and evidence

[UCIe 3.0 §1.2.2 · PDF p.45](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.2.3 · PDF p.46](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.3 · PDF p.47](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §2.1 · PDF p.53](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §2.2 · PDF p.54](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §2.3 · PDF p.55](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.1 · PDF p.59](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.2 · PDF p.130](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.7 · PDF p.175](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.7.2.4 · PDF p.228](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §6.0 · PDF p.258](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.4.1 · PDF p.550](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §A · PDF p.582](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §B · PDF p.585](https://www.uciexpress.org/3-0-spec-download)

Integration test · [Compliance testing](SS-COMPLY.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[optional](PNR-optional.md) · Unassigned

## 설계 기록 · 비채택 구성의 광고 차단

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-COMPLY](SS-COMPLY.md) → [UCIE-SCOPE](IP-UCIE-SCOPE.md) → V-UCIE-SCOPE

**신규 검증 · 시험 예정**

기능 제외는 이번 설계 제안이며 규격의 일괄 면제 선언이 아니다.

## 시험과 합격 기준

x32 전용 상대, PCIe·CXL.io DLLP 등 비채택 조합을 제시한다. 허위 광고·합의·잘못된 트래픽 개시가 0건인지 확인한다.

## 기존 시험을 조사할 출발점

[ucie/995](V-ucie-995.md) · [need/phy](V-hbf-phy.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [optional · unallocated](PNR-optional.md)

[상태 해석](../method.md)
