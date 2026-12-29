# Compliance testing

`SS-COMPLY` · [Guide](../guide.md) · [Design status](../../index.html)

Record the independent partner, test equipment, protocols and options covered by each result.

SoC requirement · [SOC-10](SOC-10.md)

| Requirement | Review |
| --- | --- |
| [Test the adapter against an independent partner](IP-UCIE-GOLD.md) | [Blocked](V-UCIE-GOLD.md) |
| [Run physical compliance tests on the chosen package](IP-UCIE-PHYTEST.md) | [Blocked](V-UCIE-PHYTEST.md) |
| [Decline configurations this design does not support](IP-UCIE-SCOPE.md) | [Test planned](V-UCIE-SCOPE.md) |

## 설계 기록 · 적합성·독립 상대·제외 범위

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → SS-COMPLY

시험 장치와 독립 상대, 외부 프로토콜 및 미채택 옵션에 대해 판정 범위를 기록한다.

3건 · 시험 예정 1 · 차단 2

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-GOLD](IP-UCIE-GOLD.md) | 독립 상대와 어댑터 준수 시험 | unassessed | [차단](V-UCIE-GOLD.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [system · external](PNR-system.md) |
| [UCIE-PHYTEST](IP-UCIE-PHYTEST.md) | 독립 PHY 적합성 시험 | unassessed | [차단](V-UCIE-PHYTEST.md) | [phy · external](PNR-phy.md) / [package · external](PNR-package.md) |
| [UCIE-SCOPE](IP-UCIE-SCOPE.md) | 비채택 구성의 광고 차단 | unassessed | [시험 예정](V-UCIE-SCOPE.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [optional · unallocated](PNR-optional.md) |
