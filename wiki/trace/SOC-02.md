# Connect dies from different suppliers

`SOC-02` · [Guide](../guide.md) · [Design status](../../index.html)

Agree on Streaming Format 6 and the HBF profile for AXI over UCIe. Recover from errors without losing requests or sending responses to the wrong host.

Architecture goal · [ARD-02](ARD-02.md)

| Subsystem | What it must do |
| --- | --- |
| [UCIe adapter and PHY](SS-ADAPTER.md) | Agree on a mode, handle retries and retrain the link. Measure electrical limits on a physical link. |
| [AXI over UCIe](SS-AOU.md) | Check field widths, flow control and HBF messages against an independent implementation. |

## How to verify this SoC requirement

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) · [HBF 0.7.0 p.55](../../raw/hbf.pdf#page=55) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.7 · PDF p.92](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [AoU 0.8 p.61](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=61)

Start both ends in either order, delay Sync and request retraining while traffic is in flight. Compare all accepted transactions against an independent model. Require zero premature transfers, missing replies, duplicates, altered payloads or wrong IDs.

20 requirements across 2 subsystems · 2 blocked · 1 deferred · 9 need evidence · 8 passed

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-ADAPTER · UCIe adapter and PHY](SS-ADAPTER.md) | [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) · [UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) | [ucie/1064](IP-ucie-1064.md) | No data moves before both ends are active. Every accepted request completes exactly once. An incompatible partner cannot start normal traffic. | [Blocked](V-ucie-1064.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted |
| [SS-AOU · AXI over UCIe](SS-AOU.md) | [HBF 0.7.0 p.55](../../raw/hbf.pdf#page=55) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [AoU 0.8 p.61](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=61) | [ucie/3366.1](IP-ucie-3366.1.md) | The expected profile and Sync exchange precede HBF traffic. All fields round-trip unchanged. A Basic Profile session cannot count as an HBF pass. | [Needs evidence](V-ucie-3366.1.md) | [hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree<br>[missing](PNR-missing.md) · Separate scope |

Open question · Both link configurations completed 1,024 starts and eight pending reads each. Test externally driven requests during training, resolve the draft Error message format and qualify an independent partner.

## 29 December engineering tests

These results cover the stated scenarios. The original review counts remain above.

| Check | Retest | What ran |
| --- | --- | --- |
| [ucie/1064](V-ucie-1064.md) | Scenario passed | Each link configuration completed 1,024 starts with both first-flit orderings. Both also served one pending read exactly once in each of eight delay cases. |
| [need/ucie](V-hbf-ucie.md) | Partial | Both RTL link configurations completed their startup trials, and the integrated channels recovered after reset. The isolated Format 6 checks passed on KV260. |

[Open the run report](../../runs/2026-12-29-retry/README.md) · [All follow-ups](../retests.md)

## 설계 기록 · 다이 간 상호운용

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → SOC-02

UCIe Streaming Format 6 전송과 AoU HBF Profile을 협상한다. CRC 오류와 재전송, 단절을 처리하고 ID·USER·SYNC와 응답 귀속을 보존한다.

독립 상대 장치, 재훈련과 오류 주입, 실물 PHY 측정이 필요하다. 내부 확장 모드는 별도 시험으로 다룬다.

## 하위 검증 기준선

20건 · blocked 2 · deferred 1 · gap 9 · pass 8

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [UCIe 어댑터와 PHY](SS-ADAPTER.md) | 상대와 모드·상태를 합의하고 전송 오류와 재훈련을 처리한다. 전기 조건은 실물 링크에서 측정한다. | 11 |
| [AXI over UCIe](SS-AOU.md) | 채널별 흐름 제어와 필드 폭을 지키고 HBF Profile의 메시지를 독립 상대와 교환한다. | 9 |
