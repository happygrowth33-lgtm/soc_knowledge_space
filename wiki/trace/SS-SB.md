# Sideband traffic

`SS-SB` · [Guide](../guide.md) · [Design status](../../index.html)

Route requests, track credits and complete transactions in order even after an error.

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → SS-SB · [Open this subsystem](../../index.html#arch/SS-SB)

## Sources and test procedure

[HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27) · [UCIe 3.0 §7.1.2.1 · PDF p.272](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.3 · PDF p.297](https://www.uciexpress.org/3-0-spec-download)

**Test setup** · Mix register reads and writes with management messages, block the main link and exhaust sideband credits. Inject a late response and a timeout.

**Pass criterion** · Each accepted request receives one matching completion or a recorded timeout. Credits never go negative. A late response cannot complete the next mailbox request.

**Save for review** · Mailbox request and response log, access masks, credit counts and first timeout

Example · [UCIE-SBREG](IP-UCIE-SBREG.md) → [Test planned](V-UCIE-SBREG.md) → [hbf_sbreg](PNR-hbf_sbreg.md) · Not run (previously block accepted) / [hbf_sbreg_host](PNR-hbf_sbreg_host.md) · Not run (previously block accepted) / [npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree)

## Proposed tests · 3 requirements

3 planned

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [UCIE-SBREG](IP-UCIE-SBREG.md) | [UCIe 3.0 §7.1.1 · PDF p.269](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2.1 · PDF p.272](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27) | Check addresses, access width and response codes. At offset 0x8004, wait for busy to clear before sending another request through 0x8010. | [Test planned](V-UCIE-SBREG.md) | [hbf_sbreg](PNR-hbf_sbreg.md) · Not run (previously block accepted)<br>[hbf_sbreg_host](PNR-hbf_sbreg_host.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree) |
| [UCIE-SBMSG](IP-UCIE-SBMSG.md) | [UCIe 3.0 §7.0 · PDF p.268](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1 · PDF p.268](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2 · PDF p.272](https://www.uciexpress.org/3-0-spec-download) · [+4 more](IP-UCIE-SBMSG.md) | Vary the opcode, length, destination and payload. Invalid packets must leave control registers and link state unchanged. | [Test planned](V-UCIE-SBMSG.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_sbreg](PNR-hbf_sbreg.md) · Not run (previously block accepted) |
| [UCIE-SBCREDIT](IP-UCIE-SBCREDIT.md) | [UCIe 3.0 §7.1.3 · PDF p.297](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.3.1 · PDF p.298](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.3.2 · PDF p.298](https://www.uciexpress.org/3-0-spec-download) · [+2 more](IP-UCIE-SBCREDIT.md) | Exhaust credits, stall the partner and resume traffic. Check for missing replies, negative credits and a link that never recovers. | [Test planned](V-UCIE-SBCREDIT.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_sbreg_host](PNR-hbf_sbreg_host.md) · Not run (previously block accepted) |

## 설계 기록 · 사이드밴드 패킷과 진행 보장

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → SS-SB

레지스터와 메시지의 라우팅, 크레딧, 완료 순서와 오류 복구를 검증한다.

3건 · 시험 예정 3

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-SBREG](IP-UCIE-SBREG.md) | 사이드밴드 레지스터 요청 | unassessed | [시험 예정](V-UCIE-SBREG.md) | [hbf_sbreg · not_run](PNR-hbf_sbreg.md) / [hbf_sbreg_host · not_run](PNR-hbf_sbreg_host.md) / [npu_link_host · not_run](PNR-npu_link_host.md) |
| [UCIE-SBMSG](IP-UCIE-SBMSG.md) | 데이터 유무별 사이드밴드 메시지 | unassessed | [시험 예정](V-UCIE-SBMSG.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_sbreg · not_run](PNR-hbf_sbreg.md) |
| [UCIE-SBCREDIT](IP-UCIE-SBCREDIT.md) | 사이드밴드 진행·무결성 | unassessed | [시험 예정](V-UCIE-SBCREDIT.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_sbreg_host · not_run](PNR-hbf_sbreg_host.md) |
