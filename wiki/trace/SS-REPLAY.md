# Link retries

`SS-REPLAY` · [Guide](../guide.md) · [Design status](../../index.html)

Check CRC coverage, sequence numbers and replay after a loss, duplicate or retraining event.

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → SS-REPLAY · [Open this subsystem](../../index.html#arch/SS-REPLAY)

## Sources and test procedure

[UCIe 3.0 §3.3.4 · PDF p.80](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.7 · PDF p.92](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download)

**Test setup** · Compare the two CRCs against the reference on 1,008 single-bit vectors, zeros and a byte ramp. Then corrupt, drop and duplicate flits around sequence wrap.

**Pass criterion** · Both CRCs match for every vector. A corrupted half never reaches the host as valid data. For the additional project integrity goal no missing or duplicate transfer may pass silently.

**Save for review** · Reference version, vector results, fault locations, ACK and NAK trace, delivery comparison and selected mode

Example · [UCIE-CRC](IP-UCIE-CRC.md) → [Test planned](V-UCIE-CRC.md) → [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed

## Proposed tests · 8 requirements

1 blocked · 3 conditional · 4 planned

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [UCIE-HDR](IP-UCIE-HDR.md) | [UCIe 3.0 §3.3.4 · PDF p.80](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27) | Test all 255 sequence values with each of three header settings. Updating bits 13 and 12 must leave the flit type unchanged. | [Test planned](V-UCIE-HDR.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed |
| [UCIE-CRC](IP-UCIE-CRC.md) | [UCIe 3.0 §3.7 · PDF p.92](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.3.4 · PDF p.80](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.5 · PDF p.551](https://www.uciexpress.org/3-0-spec-download) | Compare both CRCs with the reference circuit using 1,008 single-bit inputs, all zeros and a byte ramp. A bad half must never reach the host as valid data. | [Test planned](V-UCIE-CRC.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed |
| [UCIE-REPLAY](IP-UCIE-REPLAY.md) | [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.5 · PDF p.89](https://www.uciexpress.org/3-0-spec-download) | Exercise 254 → 255 → 1, late acknowledgements and a full retry buffer. The sender must keep every unacknowledged flit until it is safe to reuse its slot. | [Test planned](V-UCIE-REPLAY.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed |
| [UCIE-LOSS](IP-UCIE-LOSS.md) | [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.10 · PDF p.250](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) | Drop or duplicate a complete flit without a PHY warning. The earlier test delivered incorrect data in all 20 trials of each fault. Define how both ends detect and report it. | [Blocked](V-UCIE-LOSS.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[phy](PNR-phy.md) · External review |
| [UCIE-VENDOR](IP-UCIE-VENDOR.md) | [UCIe 3.0 §3.2.1.2 · PDF p.63](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.7 · PDF p.92](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2.2 · PDF p.275](https://www.uciexpress.org/3-0-spec-download) · [+1 more](IP-UCIE-VENDOR.md) | Test new, old and standard partners. Clear the private mode on restart and use it only when both ends support the same version. | [If selected](V-UCIE-VENDOR.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed |
| [UCIE-STATE](IP-UCIE-STATE.md) | [UCIe 3.0 §3.5 · PDF p.89](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.7 · PDF p.168](https://www.uciexpress.org/3-0-spec-download) · [+14 more](IP-UCIE-STATE.md) | Force retraining from either end during traffic. Complete each request once or report its failure. Reject stale responses after a new session starts. | [Test planned](V-UCIE-STATE.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted) |
| [UCIE-PM](IP-UCIE-PM.md) | [UCIe 3.0 §3.6 · PDF p.90](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.9 · PDF p.172](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.7 · PDF p.535](https://www.uciexpress.org/3-0-spec-download) · [+4 more](IP-UCIE-PM.md) | The current adapter declines L1 and L2. Verify that the partner receives the refusal and outstanding traffic can continue. | [If selected](V-UCIE-PM.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed |
| [UCIE-PARITY](IP-UCIE-PARITY.md) | [UCIe 3.0 §3.9 · PDF p.95](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.9 · PDF p.488](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.10 · PDF p.489](https://www.uciexpress.org/3-0-spec-download) · [+3 more](IP-UCIE-PARITY.md) | Enable and disable the test, inject a fault and try an unsupported partner. Compare counters and make sure normal traffic stays intact. | [If selected](V-UCIE-PARITY.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed |

## 설계 기록 · 어댑터와 재전송

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → SS-REPLAY

헤더와 CRC의 보호 구간, 순번 순환과 재전송 버퍼, 유실·중복·재훈련 시 처리를 점검한다.

8건 · 시험 예정 4 · 조건부 3 · 차단 1

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-HDR](IP-UCIE-HDR.md) | 재시도 헤더와 NOP | unassessed | [시험 예정](V-UCIE-HDR.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
| [UCIE-CRC](IP-UCIE-CRC.md) | 두 구간 CRC와 비트 순서 | unassessed | [시험 예정](V-UCIE-CRC.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
| [UCIE-REPLAY](IP-UCIE-REPLAY.md) | ACK·NAK와 순번 순환 | unassessed | [시험 예정](V-UCIE-REPLAY.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
| [UCIE-LOSS](IP-UCIE-LOSS.md) | 무표시 유실·중복의 처리 계약 | unassessed | [차단](V-UCIE-LOSS.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [phy · external](PNR-phy.md) |
| [UCIE-VENDOR](IP-UCIE-VENDOR.md) | 전용 순번 확장의 격리 | unassessed | [조건부](V-UCIE-VENDOR.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
| [UCIE-STATE](IP-UCIE-STATE.md) | 재훈련과 세션 보존 | unassessed | [시험 예정](V-UCIE-STATE.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) |
| [UCIE-PM](IP-UCIE-PM.md) | L1·L2 진입과 거절 | unassessed | [조건부](V-UCIE-PM.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
| [UCIE-PARITY](IP-UCIE-PARITY.md) | 실시간 패리티 시험 | unassessed | [조건부](V-UCIE-PARITY.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
