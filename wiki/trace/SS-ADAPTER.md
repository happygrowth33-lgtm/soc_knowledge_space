# UCIe adapter and PHY

`SS-ADAPTER` · [Guide](../guide.md) · [Design status](../../index.html)

Agree on a mode, handle retries and retrain the link. Measure electrical limits on a physical link.

SoC requirement · [SOC-02](SOC-02.md)

| Requirement | Review |
| --- | --- |
| [Keep AXI traffic intact across UCIe](IP-hbf-ucie.md) | [Blocked](V-hbf-ucie.md) |
| [Recover when either end of the link disconnects](IP-ucie-971.md) | [Passed](V-ucie-971.md) |
| [Wait until both ends are ready](IP-ucie-1064.md) | [Blocked](V-ucie-1064.md) |
| [Verify the physical 64-lane link](IP-hbf-phy.md) | [Deferred](V-hbf-phy.md) |
| [Agree on the same streaming format](IP-ucie-995.md) | [Passed](V-ucie-995.md) |
| [Keep a session intact during retraining](IP-ucie-999.md) | [Passed](V-ucie-999.md) |
| [Replay damaged traffic in order](IP-ucie-999_2.md) | [Passed](V-ucie-999_2.md) |
| [Enter or decline a low-power state safely](IP-ucie-999_3.md) | [Needs evidence](V-ucie-999_3.md) |
| [Handle a link partner that does not respond](IP-ucie-1004.md) | [Passed](V-ucie-1004.md) |
| [Read the link capabilities](IP-ucie-1012.md) | [Needs evidence](V-ucie-1012.md) |
| [Protect the flit header and both CRCs](IP-ucie-1014.md) | [Passed](V-ucie-1014.md) |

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
