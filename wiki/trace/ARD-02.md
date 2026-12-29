# Connect dies from different suppliers

`ARD-02` · [Guide](../guide.md) · [Design status](../../index.html)

Agree on Streaming Format 6 and the HBF profile for AXI over UCIe. Recover from errors without losing requests or sending responses to the wrong host.

SoC requirement · [SOC-02](SOC-02.md)

## Can an independent host exchange HBF traffic without losing a request?

A link can start successfully and still use the wrong message format. The host must recognize the flash profile, route every response to its requester and recover after an error.

**Source references** · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) · [HBF 0.7.0 p.55](../../raw/hbf.pdf#page=55) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.7 · PDF p.92](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [AoU 0.8 p.61](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=61)

### Operating conditions

Use Streaming Format 6 and the candidate AoU HBF profile. Appendix D of AoU 0.8 is a draft. The project currently selects the Basic Profile. Keep private retry extensions disabled for the interoperability run.

### What must pass

Start both ends in either order, delay Sync and request retraining while traffic is in flight. Compare all accepted transactions against an independent model. Require zero premature transfers, missing replies, duplicates, altered payloads or wrong IDs.

### Firmware responsibilities

Record both advertised profiles, the negotiated mode, startup events, retry counters and the first failing transaction. Preserve the trace before resetting either partner.

### What remains open

Both link configurations completed 1,024 starts and eight pending reads each. Test externally driven requests during training, resolve the draft Error message format and qualify an independent partner.

## From the SoC to the physical blocks

20 requirements across 2 subsystems · 2 blocked · 1 deferred · 9 need evidence · 8 passed

**Blocked reviews** · [need/ucie](V-hbf-ucie.md) · [ucie/1064](V-ucie-1064.md)

Each subsystem has one example below. Open it for its full IP list, test evidence and layout history.

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-ADAPTER · UCIe adapter and PHY](SS-ADAPTER.md) | [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) · [UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) | [ucie/1064](IP-ucie-1064.md) | No data moves before both ends are active. Every accepted request completes exactly once. An incompatible partner cannot start normal traffic. | [Blocked](V-ucie-1064.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted |
| [SS-AOU · AXI over UCIe](SS-AOU.md) | [HBF 0.7.0 p.55](../../raw/hbf.pdf#page=55) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [AoU 0.8 p.61](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=61) | [ucie/3366.1](IP-ucie-3366.1.md) | The expected profile and Sync exchange precede HBF traffic. All fields round-trip unchanged. A Basic Profile session cannot count as an HBF pass. | [Needs evidence](V-ucie-3366.1.md) | [hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree<br>[missing](PNR-missing.md) · Separate scope |

### All physical targets

An IP can use several targets. The recorded stage applies to the reviewed block configuration. Open a target for the original report or the scope of its separate review.

| Target | Place and route | Linked IPs | Reason to review again |
| --- | --- | --- | --- |
| [missing](PNR-missing.md) | Separate scope | 5 | — |
| [phy](PNR-phy.md) | Separate scope | 1 | — |
| [hbf_link_dev](PNR-hbf_link_dev.md) | Block accepted | 11 | — |
| [hbf_route](PNR-hbf_route.md) | Block accepted | 1 | — |
| [hbf_wr_ctl](PNR-hbf_wr_ctl.md) | Block accepted | 1 | Check the write directory connections and timing. |
| [npu_link_host](PNR-npu_link_host.md) | Clock tree | 8 | — |
| [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) | Clock tree | 10 | Repeat synthesis and routing after changes to the header and CRC input order. |

Related goals · [ARD-01](ARD-01.md) · [ARD-09](ARD-09.md) · [ARD-10](ARD-10.md)

[All architecture goals](../ARD.md) · [Dashboard](../../index.html#arch/ARD-02)

## 29 December engineering tests

These results cover the stated scenarios. The original review counts remain above.

| Check | Retest | What ran |
| --- | --- | --- |
| [ucie/1064](V-ucie-1064.md) | Scenario passed | Each link configuration completed 1,024 starts with both first-flit orderings. Both also served one pending read exactly once in each of eight delay cases. |
| [need/ucie](V-hbf-ucie.md) | Partial | Both RTL link configurations completed their startup trials, and the integrated channels recovered after reset. The isolated Format 6 checks passed on KV260. |

[Open the run report](../../runs/2026-12-29-retry/README.md) · [All follow-ups](../retests.md)

## 설계 기록 · 다이 간 상호운용

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

서로 다른 설계자가 만든 호스트와 베이스 다이가 같은 인터페이스로 기동하고 장애에서 복구해야 한다.

## 근거

HBF §5~6, UCIe 3.0 §3, AoU 0.8 Appendix D

## 배정된 SoC 요구사항

[SOC-02](SOC-02.md) · UCIe Streaming Format 6 전송과 AoU HBF Profile을 협상한다. CRC 오류와 재전송, 단절을 처리하고 ID·USER·SYNC와 응답 귀속을 보존한다.

## 검토 조건

독립 상대 장치, 재훈련과 오류 주입, 실물 PHY 측정이 필요하다. 내부 확장 모드는 별도 시험으로 다룬다.
