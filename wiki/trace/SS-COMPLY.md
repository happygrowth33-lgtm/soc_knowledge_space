# Compliance testing

`SS-COMPLY` · [Guide](../guide.md) · [Design status](../../index.html)

Record the independent partner, test equipment, protocols and options covered by each result.

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → SS-COMPLY · [Open this subsystem](../../index.html#arch/SS-COMPLY)

## Sources and test procedure

[UCIe 3.0 §9.5.4 · PDF p.507](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §11.2 · PDF p.580](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §11.3 · PDF p.581](https://www.uciexpress.org/3-0-spec-download)

**Test setup** · Run the adapter and PHY against an independent reference partner using the selected package and speed. Include unsupported configurations and recovery from link failure.

**Pass criterion** · Pass each applicable test in the agreed profile with no unresolved mismatch. Record why each excluded option is outside scope. Keep PHY, adapter and HBF results separate.

**Save for review** · Partner identity and revision, test settings, calibration records, case results and reviewed exclusions

Example · [UCIE-GOLD](IP-UCIE-GOLD.md) → [Blocked](V-UCIE-GOLD.md) → [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed / [system](PNR-system.md) · External review

## Proposed tests · 3 requirements

2 blocked · 1 test planned

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [UCIE-GOLD](IP-UCIE-GOLD.md) | [UCIe 3.0 §9.5.4 · PDF p.507](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.1 · PDF p.507](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.2 · PDF p.508](https://www.uciexpress.org/3-0-spec-download) · [+9 more](IP-UCIE-GOLD.md) | Run normal, error and recovery traffic in both directions. Separate adapter compliance from the HBF protocol tests above it. | [Blocked](V-UCIE-GOLD.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[system](PNR-system.md) · External review |
| [UCIE-PHYTEST](IP-UCIE-PHYTEST.md) | [UCIe 3.0 §9.5.3.36 · PDF p.501](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.37 · PDF p.503](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.4.3 · PDF p.508](https://www.uciexpress.org/3-0-spec-download) · [+7 more](IP-UCIE-PHYTEST.md) | Compare injected faults with measured results across speeds and lanes. Exit test mode and verify the first normal transaction. | [Blocked](V-UCIE-PHYTEST.md) | [phy](PNR-phy.md) · External review<br>[package](PNR-package.md) · External review |
| [UCIE-SCOPE](IP-UCIE-SCOPE.md) | [UCIe 3.0 §1.2.2 · PDF p.45](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.2.3 · PDF p.46](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.3 · PDF p.47](https://www.uciexpress.org/3-0-spec-download) · [+11 more](IP-UCIE-SCOPE.md) | Offer only incompatible modes such as x32 or PCIe-only traffic. The HBF link must never advertise a false match or start a transfer. | [Test planned](V-UCIE-SCOPE.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[optional](PNR-optional.md) · Unassigned |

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
