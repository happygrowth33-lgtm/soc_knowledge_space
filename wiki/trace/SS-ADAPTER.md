# UCIe adapter and PHY

`SS-ADAPTER` · [Guide](../guide.md) · [Design status](../../index.html)

Agree on a mode, handle retries and retrain the link. Measure electrical limits on a physical link.

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → SS-ADAPTER · [Open this subsystem](../../index.html#arch/SS-ADAPTER)

## Sources and test procedure

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) · [UCIe 3.0 §2.4.4 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download)

**Test setup** · Delay startup at one end, issue an early request, retrain under load and repeat with a partner that lacks Format 6.

**Pass criterion** · No data moves before both ends are active. Every accepted request completes exactly once. An incompatible partner cannot start normal traffic.

**Save for review** · Negotiation transcript, first request timestamps, retry counters and independent receive log

Example · [ucie/1064](IP-ucie-1064.md) → [Blocked](V-ucie-1064.md) → [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed / [hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted

## Baseline review · 11 requirements

2 blocked · 1 deferred · 2 need evidence · 6 passed

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [need/ucie](IP-hbf-ucie.md) | [hbf_requirements.toml L52](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L52) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [+8 more](IP-hbf-ucie.md) | Both ends must agree on the HBF profile, handle backpressure and recover from link errors without losing, duplicating or misrouting data. | [Blocked](V-hbf-ucie.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted |
| [ucie/971](IP-ucie-971.md) | [HBF 0.7.0 p.25](../../raw/hbf.pdf#page=25) | Drop each end in turn. Both partners must report the disconnect and resume without accepting stale data. | [Passed](V-ucie-971.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted |
| [ucie/1064](IP-ucie-1064.md) | [HBF 0.7.0 p.28](../../raw/hbf.pdf#page=28) | Hold one partner in startup and send an early request. The link must neither accept it too soon nor leave it waiting forever. | [Blocked](V-ucie-1064.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted |
| [need/phy](IP-hbf-phy.md) | [hbf_requirements.toml L58](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L58) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [+8 more](IP-hbf-phy.md) | Check the UCIe-A interface on a physical link, including training, lane repair, signaling and electrical limits. | [Deferred](V-hbf-phy.md) | [phy](PNR-phy.md) · Separate scope |
| [ucie/995](IP-ucie-995.md) | [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) | Both partners must advertise and select Streaming Format 6 before exchanging HBF traffic. | [Passed](V-ucie-995.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed |
| [ucie/999](IP-ucie-999.md) | [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) | Start retraining with traffic in flight. Check that each outstanding transaction completes once or reports an explicit failure. | [Passed](V-ucie-999.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed |
| [ucie/999_2](IP-ucie-999_2.md) | [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) | Drop, repeat and corrupt flits. Compare the delivered data with the original stream and flag every missing or duplicated transfer. | [Passed](V-ucie-999_2.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed |
| [ucie/999_3](IP-ucie-999_3.md) | [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) | Request L1 and L2 under load. Check the response and verify that neither partner loses track of outstanding traffic. | [Needs evidence](V-ucie-999_3.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed |
| [ucie/1004](IP-ucie-1004.md) | [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) | Change which side advertises first, delay the reply and check the timeout and recovery behavior. | [Passed](V-ucie-1004.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed |
| [ucie/1012](IP-ucie-1012.md) | [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) | Compare the link’s advertised capabilities with the configuration that firmware discovers and the mode the endpoints select. | [Needs evidence](V-ucie-1012.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed |
| [ucie/1014](IP-ucie-1014.md) | [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) | Compare the header and each half of the flit against the reference encoding. Check the response to injected bit errors. | [Passed](V-ucie-1014.md) | [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed |

## 29 December engineering tests

These results cover the stated scenarios. The original review counts remain above.

| Check | Retest | What ran |
| --- | --- | --- |
| [ucie/1064](V-ucie-1064.md) | Scenario passed | Each link configuration completed 1,024 starts with both first-flit orderings. Both also served one pending read exactly once in each of eight delay cases. |
| [need/ucie](V-hbf-ucie.md) | Partial | Both RTL link configurations completed their startup trials, and the integrated channels recovered after reset. The isolated Format 6 checks passed on KV260. |

[Open the run report](../../runs/2026-12-29-retry/README.md) · [All follow-ups](../retests.md)

## 설계 기록 · UCIe 어댑터와 PHY

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → SS-ADAPTER

상대와 모드·상태를 합의하고 전송 오류와 재훈련을 처리한다. 전기 조건은 실물 링크에서 측정한다.

11건 · blocked 2 · deferred 1 · gap 2 · pass 6

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/ucie](IP-hbf-ucie.md) | AXI 전송과 UCIe CRC·재시도 | partial | [blocked](V-hbf-ucie.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md) |
| [ucie/971](IP-ucie-971.md) | 양단 단절 보고와 복구 | full | [pass](V-ucie-971.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md) |
| [ucie/1064](IP-ucie-1064.md) | 기동 순서와 조기 요청 | full | [blocked](V-ucie-1064.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md) |
| [need/phy](IP-hbf-phy.md) | 64레인 UCIe PHY | deferred | [deferred](V-hbf-phy.md) | [phy · 별도 판정](PNR-phy.md) |
| [ucie/995](IP-ucie-995.md) | Streaming·Format 6 협상 | full | [pass](V-ucie-995.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |
| [ucie/999](IP-ucie-999.md) | 재훈련 중 세션 유지 | full | [pass](V-ucie-999.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |
| [ucie/999_2](IP-ucie-999_2.md) | 플릿 재전송과 순서 보존 | full | [pass · 관찰](V-ucie-999_2.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |
| [ucie/999_3](IP-ucie-999_3.md) | 저전력 L1·L2 | absent | [gap](V-ucie-999_3.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |
| [ucie/1004](IP-ucie-1004.md) | 독립 협상과 무응답 처리 | full | [pass](V-ucie-1004.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |
| [ucie/1012](IP-ucie-1012.md) | Link Capability 조회 | unknown | [gap](V-ucie-1012.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |
| [ucie/1014](IP-ucie-1014.md) | 플릿 헤더와 CRC | full | [pass · 관찰](V-ucie-1014.md) | [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |
