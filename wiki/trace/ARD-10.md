# Qualify the physical UCIe link

`ARD-10` · [Guide](../guide.md) · [Design status](../../index.html)

Test the x64 link at 32 GT/s with an independent partner. Make capabilities, faults and recovery history available to firmware.

SoC requirement · [SOC-10](SOC-10.md)

## Will the packaged UCIe link train, recover and interoperate in the field?

Digital loopback can hide wiring errors, marginal clocks and incompatible capability registers. The final package must work with an independent link partner.

**Source references** · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.79](../../raw/hbf.pdf#page=79) · [UCIe 3.0 §4.5 · PDF p.124](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.10 · PDF p.250](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5 · PDF p.462](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §11.2 · PDF p.580](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §11.3 · PDF p.581](https://www.uciexpress.org/3-0-spec-download)

### Operating conditions

Review the advanced-package x64 link at 32 GT/s. Keep the vertical flash stack distinct from UCIe-3D. Treat higher speeds, alternate widths and optional management modes according to the selected product profile.

### What must pass

Verify lane order, training, repair and recovery under the selected package conditions. Measure signal margin and raw bit errors with calibrated equipment. Compare advertised features with actual behavior on the independent partner.

### Firmware responsibilities

Capture the negotiated speed and width, training state, repaired lanes, error counters, link logs and recovery timestamps. Check that unsupported options never appear enabled.

### What remains open

Package extraction, analog measurements, an independent reference die and agreed statistical confidence for BER are outstanding. A successful KV260 diagnostic does not qualify the physical link.

## From the SoC to the physical blocks

19 requirements across 4 subsystems · 8 blocked · 4 conditional · 7 planned

**Blocked reviews** · [UCIE-BUMP](V-UCIE-BUMP.md) · [UCIE-TXRX](V-UCIE-TXRX.md) · [UCIE-CLOCK](V-UCIE-CLOCK.md) · [UCIE-SBPHY](V-UCIE-SBPHY.md) · [UCIE-BER](V-UCIE-BER.md) · [UCIE-DISC](V-UCIE-DISC.md) · [UCIE-GOLD](V-UCIE-GOLD.md) · [UCIE-PHYTEST](V-UCIE-PHYTEST.md)

Each subsystem has one example below. Open it for its full IP list, test evidence and layout history.

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-TRAIN · Link training](SS-TRAIN.md) | [HBF 0.7.0 p.28](../../raw/hbf.pdf#page=28) · [UCIe 3.0 §4.5 · PDF p.124](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3 · PDF p.131](https://www.uciexpress.org/3-0-spec-download) | [UCIE-TRAIN](IP-UCIE-TRAIN.md) | The two ends agree on the active configuration and lane map. A failed stage cannot enter Active. Timeout and retry outcomes match the selected state transition. | [Test planned](V-UCIE-TRAIN.md) | [phy](PNR-phy.md) · External review |
| [SS-SI · Signal integrity](SS-SI.md) | [HBF 0.7.0 p.79](../../raw/hbf.pdf#page=79) · [UCIe 3.0 §5.7.2 · PDF p.209](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.10 · PDF p.250](https://www.uciexpress.org/3-0-spec-download) | [UCIE-BER](IP-UCIE-BER.md) | Meet the applicable channel masks and justify the selected raw BER limit of 10⁻¹⁵ at the agreed confidence. A short test with no errors leaves this target open. | [Blocked](V-UCIE-BER.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[phy](PNR-phy.md) · External review |
| [SS-LINKFW · Link management](SS-LINKFW.md) | [UCIe 3.0 §9.5 · PDF p.462](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3 · PDF p.482](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.65](../../raw/hbf.pdf#page=65) | [UCIE-LOG](IP-UCIE-LOG.md) | Firmware identifies the channel, event order and affected operation. It clears only handled events, reports lost entries and exposes only supported features. | [Test planned](V-UCIE-LOG.md) | [npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree)<br>[software](PNR-software.md) · Not applicable |
| [SS-COMPLY · Compliance testing](SS-COMPLY.md) | [UCIe 3.0 §9.5.4 · PDF p.507](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §11.2 · PDF p.580](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §11.3 · PDF p.581](https://www.uciexpress.org/3-0-spec-download) | [UCIE-GOLD](IP-UCIE-GOLD.md) | Pass each applicable test in the agreed profile with no unresolved mismatch. Record why each excluded option is outside scope. Keep PHY, adapter and HBF results separate. | [Blocked](V-UCIE-GOLD.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[system](PNR-system.md) · External review |

### All physical targets

An IP can use several targets. The recorded stage applies to the reviewed block configuration. Open a target for the original report or the scope of its separate review.

| Target | Place and route | Linked IPs | Reason to review again |
| --- | --- | --- | --- |
| [optional](PNR-optional.md) | Unassigned | 4 | — |
| [package](PNR-package.md) | External review | 7 | — |
| [phy](PNR-phy.md) | External review | 11 | — |
| [software](PNR-software.md) | Not applicable | 5 | — |
| [system](PNR-system.md) | External review | 1 | — |
| [hbf_mgt](PNR-hbf_mgt.md) | Not run (previously block accepted) | 1 | — |
| [npu_link_host](PNR-npu_link_host.md) | Not run (previously clock tree) | 3 | — |
| [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) | Not run (previously clock tree) | 3 | Repeat synthesis and routing after changes to the header and CRC input order. |

Related goals · [ARD-02](ARD-02.md) · [ARD-05](ARD-05.md) · [ARD-06](ARD-06.md) · [ARD-09](ARD-09.md)

[All architecture goals](../ARD.md) · [Dashboard](../../index.html#arch/ARD-10)

## 설계 기록 · UCIe 물리 링크와 운영·준수 시험

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

패키지 실물에서 채널을 기동·관측·격리할 수 있고, 지원을 광고한 기능만 독립 상대와 재현할 수 있어야 한다.

## 근거

ARD-02·05·06의 상세화. UCIe 3.0 §§4~11과 부록 A·B, HBF §§5, 7.

## 배정된 SoC 요구사항

[SOC-10](SOC-10.md) · UCIe-A x64 32 GT/s의 트레이닝·배선·전기 적합성을 검증한다. FW가 지원 기능, 오류, 복구 이력을 읽을 수 있게 하고 관리·시험 기능의 적용 조건을 기록한다.

## 검토 조건

HBF 스택의 수직 적층과 호스트 UCIe-3D는 별도 선택이다. PHY 계측, 패키지 추출, 독립 적합성 결과와 FW 회귀시험을 각각 제출한다.
