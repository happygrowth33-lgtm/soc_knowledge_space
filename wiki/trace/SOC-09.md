# Protect data in transit over UCIe

`SOC-09` · [Guide](../guide.md) · [Design status](../../index.html)

Send HBF requests over UCIe 3.0 and verify the data, order and number of completions after stalls, errors and retries.

Architecture goal · [ARD-09](ARD-09.md)

| Subsystem | What it must do |
| --- | --- |
| [AXI streaming](SS-STREAM.md) | Negotiate Format 6 and verify data, flow control and responses under the HBF profile. |
| [Link retries](SS-REPLAY.md) | Check CRC coverage, sequence numbers and replay after a loss, duplicate or retraining event. |
| [FDI and RDI](SS-IFACE.md) | Vary reset, cancellation and backpressure timing on both interfaces. |
| [Sideband traffic](SS-SB.md) | Route requests, track credits and complete transactions in order even after an error. |

## How to verify this SoC requirement

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [UCIe 3.0 §3.3.4 · PDF p.80](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.7 · PDF p.92](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1 · PDF p.268](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3 · PDF p.559](https://www.uciexpress.org/3-0-spec-download) · [AoU 0.8 p.61](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=61)

Compare accepted and delivered transactions through stalls, corruption, sequence wrap, replay and retraining. Require one correct completion per accepted request, no delivery of rejected data and a defined recovery outcome for each injected fault.

22 requirements across 4 subsystems · 5 blocked · 3 conditional · 14 planned

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-STREAM · AXI streaming](SS-STREAM.md) | [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [AoU 0.8 p.61](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=61) | [UCIE-AOU](IP-UCIE-AOU.md) | For the selected draft profile, verify ID 1, revision 0 and options 0. No normal transfer precedes the required exchange. Reject an incompatible configuration explicitly. | [Blocked](V-UCIE-AOU.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree) |
| [SS-REPLAY · Link retries](SS-REPLAY.md) | [UCIe 3.0 §3.3.4 · PDF p.80](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.7 · PDF p.92](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) | [UCIE-CRC](IP-UCIE-CRC.md) | Both CRCs match for every vector. A corrupted half never reaches the host as valid data. For the additional project integrity goal no missing or duplicate transfer may pass silently. | [Test planned](V-UCIE-CRC.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed |
| [SS-IFACE · FDI and RDI](SS-IFACE.md) | [UCIe 3.0 §10.1 · PDF p.521](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2 · PDF p.539](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.2 · PDF p.563](https://www.uciexpress.org/3-0-spec-download) | [UCIE-STALL](IP-UCIE-STALL.md) | Each handshake moves exactly one transfer. No payload is delivered during the acknowledged stall. Resume without a missing command or a duplicate completion. | [Test planned](V-UCIE-STALL.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed<br>[hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Not run (previously block accepted) |
| [SS-SB · Sideband traffic](SS-SB.md) | [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27) · [UCIe 3.0 §7.1.2.1 · PDF p.272](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.3 · PDF p.297](https://www.uciexpress.org/3-0-spec-download) | [UCIE-SBREG](IP-UCIE-SBREG.md) | Each accepted request receives one matching completion or a recorded timeout. Credits never go negative. A late response cannot complete the next mailbox request. | [Test planned](V-UCIE-SBREG.md) | [hbf_sbreg](PNR-hbf_sbreg.md) · Not run (previously block accepted)<br>[hbf_sbreg_host](PNR-hbf_sbreg_host.md) · Not run (previously block accepted)<br>[npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree) |

Open question · Both link configurations completed 1,024 starts. In the earlier ordinary-mode diagnostic, all 20 unflagged drops and all 20 duplicates produced incorrect data. Recovery from silent faults, the HBF profile and independent interoperability remain open.

## 29 December engineering tests

These results cover the stated scenarios. The original review counts remain above.

| Check | Retest | What ran |
| --- | --- | --- |
| [UCIE-GATE](V-UCIE-GATE.md) | Partial | Delayed the host side for 100, 500, 1,500 and 3,000 ns on each of two channels in two configurations. All 16 pending reads completed once. No handshake occurred during the hold. |

[Open the run report](../../runs/2026-12-29-retry/README.md) · [All follow-ups](../retests.md)

## 설계 기록 · HBF 전송과 UCIe 3.0 데이터 무결성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → SOC-09

단일 UCIe-A 모듈에서 Streaming Format 6과 HBF 프로파일을 검증한다. FDI·RDI·사이드밴드, CRC와 재전송 경계에서 데이터 오인도와 중복 완료는 0건이어야 한다.

기본 상호운용 시험은 전용 확장을 끈다. 전용 모드는 양단 협상과 독립 대조가 필요하다. 동종 RTL 루프백만으로 독립 호환성을 판정하지 않는다.

## 하위 검증 계획

22건 · 시험 예정 14 · 조건부 3 · 차단 5

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [프로토콜 선택과 AXI 전송](SS-STREAM.md) | Streaming·Format 6 협상과 AoU HBF 프로파일의 데이터·흐름 제어·상태 귀속을 확인한다. | 7 |
| [어댑터와 재전송](SS-REPLAY.md) | 헤더와 CRC의 보호 구간, 순번 순환과 재전송 버퍼, 유실·중복·재훈련 시 처리를 점검한다. | 8 |
| [FDI와 RDI 경계](SS-IFACE.md) | 각 인터페이스의 리셋·핸드셰이크·취소·역압·상태 전이를 서로 다른 타이밍으로 검증한다. | 4 |
| [사이드밴드 패킷과 진행 보장](SS-SB.md) | 레지스터와 메시지의 라우팅, 크레딧, 완료 순서와 오류 복구를 검증한다. | 3 |
