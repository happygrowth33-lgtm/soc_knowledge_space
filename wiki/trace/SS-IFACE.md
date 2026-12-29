# FDI and RDI

`SS-IFACE` · [Guide](../guide.md) · [Design status](../../index.html)

Vary reset, cancellation and backpressure timing on both interfaces.

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → SS-IFACE · [Open this subsystem](../../index.html#arch/SS-IFACE)

## Sources and test procedure

[UCIe 3.0 §10.1 · PDF p.521](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2 · PDF p.539](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.2 · PDF p.563](https://www.uciexpress.org/3-0-spec-download)

**Test setup** · Stall the FDI and RDI paths independently and simultaneously. Vary reset and cancellation at the boundary of an accepted transfer.

**Pass criterion** · Each handshake moves exactly one transfer. No payload is delivered during the acknowledged stall. Resume without a missing command or a duplicate completion.

**Save for review** · Cycle traces for valid, ready, stall and acknowledgement plus input and output transaction counts

Example · [UCIE-STALL](IP-UCIE-STALL.md) → [Test planned](V-UCIE-STALL.md) → [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed / [hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Not run (previously block accepted)

## Proposed tests · 4 requirements

4 planned

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [UCIE-RDI](IP-UCIE-RDI.md) | [UCIe 3.0 §10.1 · PDF p.521](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.1 · PDF p.529](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.2 · PDF p.529](https://www.uciexpress.org/3-0-spec-download) · [+6 more](IP-UCIE-RDI.md) | Vary reset timing, wake requests and clock acknowledgements. Count one transfer at each valid RDI handshake. | [Test planned](V-UCIE-RDI.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[phy](PNR-phy.md) · External review |
| [UCIE-FDI](IP-UCIE-FDI.md) | [UCIe 3.0 §10.2 · PDF p.539](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.1 · PDF p.547](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.2 · PDF p.547](https://www.uciexpress.org/3-0-spec-download) · [+7 more](IP-UCIE-FDI.md) | Delay the receiver handshake during startup. Demonstrate that the first flit reaches the protocol layer once and only after it can accept data. | [Test planned](V-UCIE-FDI.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Not run (previously block accepted) |
| [UCIE-CANCEL](IP-UCIE-CANCEL.md) | [UCIe 3.0 §10.2.4 · PDF p.549](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.5 · PDF p.551](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.7 · PDF p.92](https://www.uciexpress.org/3-0-spec-download) | Corrupt either half while the receiver is stalled. Check that the cancelled copy is discarded and the corrected replay completes exactly once. | [Test planned](V-UCIE-CANCEL.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted) |
| [UCIE-STALL](IP-UCIE-STALL.md) | [UCIe 3.0 §10.3 · PDF p.559](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.2 · PDF p.563](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3 · PDF p.564](https://www.uciexpress.org/3-0-spec-download) · [+1 more](IP-UCIE-STALL.md) | Check the stall handshake on FDI and RDI for each transition. Keep valid and ready-to-send signals low while the upper layer acknowledges the stall. | [Test planned](V-UCIE-STALL.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Not run (previously block accepted) |

## 설계 기록 · FDI와 RDI 경계

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → SS-IFACE

각 인터페이스의 리셋·핸드셰이크·취소·역압·상태 전이를 서로 다른 타이밍으로 검증한다.

4건 · 시험 예정 4

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-RDI](IP-UCIE-RDI.md) | RDI 리셋·클록·데이터 전송 | unassessed | [시험 예정](V-UCIE-RDI.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [phy · external](PNR-phy.md) |
| [UCIE-FDI](IP-UCIE-FDI.md) | FDI 기동과 수신 활성화 | unassessed | [시험 예정](V-UCIE-FDI.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md) |
| [UCIE-CANCEL](IP-UCIE-CANCEL.md) | 저지연 플릿의 수신 취소 | unassessed | [시험 예정](V-UCIE-CANCEL.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) |
| [UCIE-STALL](IP-UCIE-STALL.md) | Stall 요청·승인과 경계 | unassessed | [시험 예정](V-UCIE-STALL.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md) |
