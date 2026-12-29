# Protect data in transit over UCIe

`ARD-09` · [Guide](../guide.md) · [Design status](../../index.html)

Send HBF requests over UCIe 3.0 and verify the data, order and number of completions after stalls, errors and retries.

SoC requirement · [SOC-09](SOC-09.md)

## Does the UCIe data path preserve every accepted transaction?

A valid CRC can accompany a replayed or missing transaction. Check the sequence and ownership of each response as well as the bits in each flit.

**Source references** · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [UCIe 3.0 §3.3.4 · PDF p.80](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.7 · PDF p.92](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1 · PDF p.268](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3 · PDF p.559](https://www.uciexpress.org/3-0-spec-download) · [AoU 0.8 p.61](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=61)

### Operating conditions

Start with a single UCIe-A module using Streaming Format 6. Exercise the host, adapter, FDI, RDI and sideband paths. Keep the project’s additional silent-loss objective distinct from the protocol’s specified error model.

### What must pass

Compare accepted and delivered transactions through stalls, corruption, sequence wrap, replay and retraining. Require one correct completion per accepted request, no delivery of rejected data and a defined recovery outcome for each injected fault.

### Firmware responsibilities

Record the active format, sequence number, ACK or NAK, retry count, error source and transaction identifier. Keep the ordinary mode and negotiated vendor mode in different runs.

### What remains open

Both link configurations completed 1,024 starts. In the earlier ordinary-mode diagnostic, all 20 unflagged drops and all 20 duplicates produced incorrect data. Recovery from silent faults, the HBF profile and independent interoperability remain open.

## From the SoC to the physical blocks

22 requirements across 4 subsystems · 5 blocked · 3 conditional · 14 planned

**Blocked reviews** · [UCIE-GATE](V-UCIE-GATE.md) · [UCIE-AOU](V-UCIE-AOU.md) · [UCIE-AXI](V-UCIE-AXI.md) · [UCIE-AOUERR](V-UCIE-AOUERR.md) · [UCIE-LOSS](V-UCIE-LOSS.md)

Each subsystem has one example below. Open it for its full IP list, test evidence and layout history.

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-STREAM · AXI streaming](SS-STREAM.md) | [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [AoU 0.8 p.61](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=61) | [UCIE-AOU](IP-UCIE-AOU.md) | For the selected draft profile, verify ID 1, revision 0 and options 0. No normal transfer precedes the required exchange. Reject an incompatible configuration explicitly. | [Blocked](V-UCIE-AOU.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree) |
| [SS-REPLAY · Link retries](SS-REPLAY.md) | [UCIe 3.0 §3.3.4 · PDF p.80](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.7 · PDF p.92](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) | [UCIE-CRC](IP-UCIE-CRC.md) | Both CRCs match for every vector. A corrupted half never reaches the host as valid data. For the additional project integrity goal no missing or duplicate transfer may pass silently. | [Test planned](V-UCIE-CRC.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed |
| [SS-IFACE · FDI and RDI](SS-IFACE.md) | [UCIe 3.0 §10.1 · PDF p.521](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2 · PDF p.539](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.2 · PDF p.563](https://www.uciexpress.org/3-0-spec-download) | [UCIE-STALL](IP-UCIE-STALL.md) | Each handshake moves exactly one transfer. No payload is delivered during the acknowledged stall. Resume without a missing command or a duplicate completion. | [Test planned](V-UCIE-STALL.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Not run (previously block accepted) |
| [SS-SB · Sideband traffic](SS-SB.md) | [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27) · [UCIe 3.0 §7.1.2.1 · PDF p.272](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.3 · PDF p.297](https://www.uciexpress.org/3-0-spec-download) | [UCIE-SBREG](IP-UCIE-SBREG.md) | Each accepted request receives one matching completion or a recorded timeout. Credits never go negative. A late response cannot complete the next mailbox request. | [Test planned](V-UCIE-SBREG.md) | [hbf_sbreg](PNR-hbf_sbreg.md) · Not run (previously block accepted)<br>[hbf_sbreg_host](PNR-hbf_sbreg_host.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree) |

### All physical targets

An IP can use several targets. The recorded stage applies to the reviewed block configuration. Open a target for the original report or the scope of its separate review.

| Target | Place and route | Linked IPs | Reason to review again |
| --- | --- | --- | --- |
| [missing](PNR-missing.md) | Unassigned | 1 | — |
| [phy](PNR-phy.md) | External review | 2 | — |
| [system](PNR-system.md) | External review | 1 | — |
| [hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) | Not run (previously block accepted) | 3 | — |
| [hbf_link_dev](PNR-hbf_link_dev.md) | Not run (previously block accepted) | 8 | — |
| [hbf_sbreg](PNR-hbf_sbreg.md) | Not run (previously block accepted) | 2 | — |
| [hbf_sbreg_host](PNR-hbf_sbreg_host.md) | Not run (previously block accepted) | 2 | — |
| [npu_link_host](PNR-npu_link_host.md) | Not run (previously clock tree) | 7 | — |
| [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) | Not run (previously clock tree) | 19 | Repeat synthesis and routing after changes to the header and CRC input order. |

Related goals · [ARD-02](ARD-02.md) · [ARD-10](ARD-10.md)

[All architecture goals](../ARD.md) · [Dashboard](../../index.html#arch/ARD-09)

## 29 December engineering tests

These results cover the stated scenarios. The original review counts remain above.

| Check | Retest | What ran |
| --- | --- | --- |
| [UCIE-GATE](V-UCIE-GATE.md) | Partial | Delayed the host side for 100, 500, 1,500 and 3,000 ns on each of two channels in two configurations. All 16 pending reads completed once. No handshake occurred during the hold. |

[Open the run report](../../runs/2026-12-29-retry/README.md) · [All follow-ups](../retests.md)

## 설계 기록 · HBF 전송과 UCIe 3.0 데이터 무결성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

독립된 호스트와 HBF 채널이 같은 형식으로 연결되고 오류·역압·재훈련 중에도 거래의 내용과 순서를 지킨다.

## 근거

ARD-02의 상세화. UCIe 3.0 §§1~4, 7, 10, OCP HBF §§5~6, AoU 0.8 부록 D.

## 배정된 SoC 요구사항

[SOC-09](SOC-09.md) · 단일 UCIe-A 모듈에서 Streaming Format 6과 HBF 프로파일을 검증한다. FDI·RDI·사이드밴드, CRC와 재전송 경계에서 데이터 오인도와 중복 완료는 0건이어야 한다.

## 검토 조건

기본 상호운용 시험은 전용 확장을 끈다. 전용 모드는 양단 협상과 독립 대조가 필요하다. 동종 RTL 루프백만으로 독립 호환성을 판정하지 않는다.
