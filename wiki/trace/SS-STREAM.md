# AXI streaming

`SS-STREAM` · [Guide](../guide.md) · [Design status](../../index.html)

Negotiate Format 6 and verify data, flow control and responses under the HBF profile.

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → SS-STREAM · [Open this subsystem](../../index.html#arch/SS-STREAM)

## Sources and test procedure

[HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [AoU 0.8 p.61](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=61)

**Test setup** · Negotiate Format 6, exchange profile parameters and send Sync in both directions. Repeat with an incompatible profile and with startup traffic deliberately delayed.

**Pass criterion** · For the selected draft profile, verify ID 1, revision 0 and options 0. No normal transfer precedes the required exchange. Reject an incompatible configuration explicitly.

**Save for review** · Both peer advertisements, negotiated profile, first Sync and data timestamps and rejected case

Example · [UCIE-AOU](IP-UCIE-AOU.md) → [Blocked](V-UCIE-AOU.md) → [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed / [hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted) / [npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree)

## Proposed tests · 7 requirements

4 blocked · 3 planned

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [UCIE-TOP](IP-UCIE-TOP.md) | [UCIe 3.0 §1.0 · PDF p.38](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.1 · PDF p.42](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §1.1.1 · PDF p.42](https://www.uciexpress.org/3-0-spec-download) · [+9 more](IP-UCIE-TOP.md) | Assign one x64 module and one FDI/RDI pair to each HBF channel. Reset any one of the 16 channels and check the other 15 keep working. | [Test planned](V-UCIE-TOP.md) | [hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Not run (previously block accepted)<br>[system](PNR-system.md) · External review |
| [UCIE-NEG](IP-UCIE-NEG.md) | [UCIe 3.0 §2.0 · PDF p.51](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §2.4 · PDF p.56](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [+6 more](IP-UCIE-NEG.md) | Both partners must select the same 256-byte format with optional bytes. Do not start traffic when the partners cannot agree. | [Test planned](V-UCIE-NEG.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree) |
| [UCIE-GATE](IP-UCIE-GATE.md) | [UCIe 3.0 §3.2 · PDF p.62](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.2.1.3 · PDF p.70](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.8 · PDF p.553](https://www.uciexpress.org/3-0-spec-download) · [+1 more](IP-UCIE-GATE.md) | Delay each startup stage in turn. Check for early acceptance, missing responses and duplicate completions at the first transfer. | [Blocked](V-UCIE-GATE.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree) |
| [UCIE-FORMAT](IP-UCIE-FORMAT.md) | [UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.3 · PDF p.71](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.3.4 · PDF p.80](https://www.uciexpress.org/3-0-spec-download) · [+3 more](IP-UCIE-FORMAT.md) | Check all 256 byte positions in both directions. Two header bytes and four CRC bytes leave 250 bytes for the protocol, including its own control information. | [Test planned](V-UCIE-FORMAT.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree) |
| [UCIE-AOU](IP-UCIE-AOU.md) | [UCIe 3.0 §2.4 · PDF p.56](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.2.1.3 · PDF p.70](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [+2 more](IP-UCIE-AOU.md) | Check profile ID 1, revision 0 and options 0 before exchanging Sync. The current link selects Basic Profile 0, so an independent HBF exchange is still pending. | [Blocked](V-UCIE-AOU.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree) |
| [UCIE-AXI](IP-UCIE-AXI.md) | [UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [AoU 0.8 p.62](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=62) · [+2 more](IP-UCIE-AXI.md) | Exercise the 8 SYNC bits, 9 USER bits and 14 ID bits where the HBF profile uses them. Check for lost data, duplicate responses and credit overruns. | [Blocked](V-UCIE-AXI.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree) |
| [UCIE-AOUERR](IP-UCIE-AOUERR.md) | [UCIe 3.0 §2.4 · PDF p.56](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §11.1 · PDF p.580](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [+2 more](IP-UCIE-AOUERR.md) | Confirm the encoding with the other endpoint before assigning a reserved code. Each failed transaction must close exactly once. | [Blocked](V-UCIE-AOUERR.md) | [hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree)<br>[missing](PNR-missing.md) · Unassigned |

## 29 December engineering tests

These results cover the stated scenarios. The original review counts remain above.

| Check | Retest | What ran |
| --- | --- | --- |
| [UCIE-GATE](V-UCIE-GATE.md) | Partial | Delayed the host side for 100, 500, 1,500 and 3,000 ns on each of two channels in two configurations. All 16 pending reads completed once. No handshake occurred during the hold. |

[Open the run report](../../runs/2026-12-29-retry/README.md) · [All follow-ups](../retests.md)

## 설계 기록 · 프로토콜 선택과 AXI 전송

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → SS-STREAM

Streaming·Format 6 협상과 AoU HBF 프로파일의 데이터·흐름 제어·상태 귀속을 확인한다.

7건 · 시험 예정 3 · 차단 4

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-TOP](IP-UCIE-TOP.md) | 단일 모듈과 채널 독립성 | unassessed | [시험 예정](V-UCIE-TOP.md) | [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md) / [system · external](PNR-system.md) |
| [UCIE-NEG](IP-UCIE-NEG.md) | Streaming과 Format 6의 양단 협상 | unassessed | [시험 예정](V-UCIE-NEG.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md) |
| [UCIE-GATE](IP-UCIE-GATE.md) | 링크 기동과 첫 거래 경계 | unassessed | [차단](V-UCIE-GATE.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md) |
| [UCIE-FORMAT](IP-UCIE-FORMAT.md) | Format 6 바이트 소유권 | unassessed | [시험 예정](V-UCIE-FORMAT.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md) |
| [UCIE-AOU](IP-UCIE-AOU.md) | AoU HBF Profile 선택과 Sync | unassessed | [차단](V-UCIE-AOU.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md) |
| [UCIE-AXI](IP-UCIE-AXI.md) | 다중 포트 AXI 식별과 크레딧 | unassessed | [차단](V-UCIE-AXI.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md) |
| [UCIE-AOUERR](IP-UCIE-AOUERR.md) | AoU 오류 메시지 책임 | unassessed | [차단](V-UCIE-AOUERR.md) | [hbf_link_dev · not_run](PNR-hbf_link_dev.md) / [npu_link_host · not_run](PNR-npu_link_host.md) / [missing · unallocated](PNR-missing.md) |
