# AXI streaming

`SS-STREAM` · [Guide](../guide.md) · [Design status](../../index.html)

Negotiate Format 6 and verify data, flow control and responses under the HBF profile.

SoC requirement · [SOC-09](SOC-09.md)

| Requirement | Review |
| --- | --- |
| [Keep one link independent of the next](IP-UCIE-TOP.md) | [Test planned](V-UCIE-TOP.md) |
| [Agree on Streaming Format 6](IP-UCIE-NEG.md) | [Test planned](V-UCIE-NEG.md) |
| [Hold the first request until the link is ready](IP-UCIE-GATE.md) | [Blocked](V-UCIE-GATE.md) |
| [Keep every byte in its assigned position](IP-UCIE-FORMAT.md) | [Test planned](V-UCIE-FORMAT.md) |
| [Start the HBF profile with a Sync message](IP-UCIE-AOU.md) | [Blocked](V-UCIE-AOU.md) |
| [Preserve AXI identifiers and credits](IP-UCIE-AXI.md) | [Blocked](V-UCIE-AXI.md) |
| [Agree on the HBF error message](IP-UCIE-AOUERR.md) | [Blocked](V-UCIE-AOUERR.md) |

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
