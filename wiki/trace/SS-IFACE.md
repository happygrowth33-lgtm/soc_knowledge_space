# FDI and RDI

`SS-IFACE` · [Guide](../guide.md) · [Design status](../../index.html)

Vary reset, cancellation and backpressure timing on both interfaces.

SoC requirement · [SOC-09](SOC-09.md)

| Requirement | Review |
| --- | --- |
| [Start transfers only when the PHY is ready](IP-UCIE-RDI.md) | [Test planned](V-UCIE-RDI.md) |
| [Wait for the protocol receiver to be ready](IP-UCIE-FDI.md) | [Test planned](V-UCIE-FDI.md) |
| [Cancel a damaged flit before AXI sees it](IP-UCIE-CANCEL.md) | [Test planned](V-UCIE-CANCEL.md) |
| [Pause transfers at a clean boundary](IP-UCIE-STALL.md) | [Test planned](V-UCIE-STALL.md) |

## 설계 기록 · FDI와 RDI 경계

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → SS-IFACE

각 인터페이스의 리셋·핸드셰이크·취소·역압·상태 전이를 서로 다른 타이밍으로 검증한다.

4건 · 시험 예정 4

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-RDI](IP-UCIE-RDI.md) | RDI 리셋·클록·데이터 전송 | unassessed | [시험 예정](V-UCIE-RDI.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [phy · external](PNR-phy.md) |
| [UCIE-FDI](IP-UCIE-FDI.md) | FDI 기동과 수신 활성화 | unassessed | [시험 예정](V-UCIE-FDI.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md) |
| [UCIE-CANCEL](IP-UCIE-CANCEL.md) | 저지연 플릿의 수신 취소 | unassessed | [시험 예정](V-UCIE-CANCEL.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) |
| [UCIE-STALL](IP-UCIE-STALL.md) | Stall 요청·승인과 경계 | unassessed | [시험 예정](V-UCIE-STALL.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md) |
