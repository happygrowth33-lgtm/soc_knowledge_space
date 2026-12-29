# Link retries

`SS-REPLAY` · [Guide](../guide.md) · [Design status](../../index.html)

Check CRC coverage, sequence numbers and replay after a loss, duplicate or retraining event.

SoC requirement · [SOC-09](SOC-09.md)

| Requirement | Review |
| --- | --- |
| [Keep acknowledgements out of the flit type](IP-UCIE-HDR.md) | [Test planned](V-UCIE-HDR.md) |
| [Check both halves of each flit](IP-UCIE-CRC.md) | [Test planned](V-UCIE-CRC.md) |
| [Replay each flit once, even at rollover](IP-UCIE-REPLAY.md) | [Test planned](V-UCIE-REPLAY.md) |
| [Catch a missing or duplicated flit](IP-UCIE-LOSS.md) | [Blocked](V-UCIE-LOSS.md) |
| [Use the private retry extension only by agreement](IP-UCIE-VENDOR.md) | [If selected](V-UCIE-VENDOR.md) |
| [Keep outstanding requests safe during retraining](IP-UCIE-STATE.md) | [Test planned](V-UCIE-STATE.md) |
| [Handle requests to save power](IP-UCIE-PM.md) | [If selected](V-UCIE-PM.md) |
| [Check optional parity testing under load](IP-UCIE-PARITY.md) | [If selected](V-UCIE-PARITY.md) |

## 설계 기록 · 어댑터와 재전송

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → SS-REPLAY

헤더와 CRC의 보호 구간, 순번 순환과 재전송 버퍼, 유실·중복·재훈련 시 처리를 점검한다.

8건 · 시험 예정 4 · 조건부 3 · 차단 1

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-HDR](IP-UCIE-HDR.md) | 재시도 헤더와 NOP | unassessed | [시험 예정](V-UCIE-HDR.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
| [UCIE-CRC](IP-UCIE-CRC.md) | 두 구간 CRC와 비트 순서 | unassessed | [시험 예정](V-UCIE-CRC.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
| [UCIE-REPLAY](IP-UCIE-REPLAY.md) | ACK·NAK와 순번 순환 | unassessed | [시험 예정](V-UCIE-REPLAY.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
| [UCIE-LOSS](IP-UCIE-LOSS.md) | 무표시 유실·중복의 처리 계약 | unassessed | [차단](V-UCIE-LOSS.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [phy · external](PNR-phy.md) |
| [UCIE-VENDOR](IP-UCIE-VENDOR.md) | 전용 순번 확장의 격리 | unassessed | [조건부](V-UCIE-VENDOR.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
| [UCIE-STATE](IP-UCIE-STATE.md) | 재훈련과 세션 보존 | unassessed | [시험 예정](V-UCIE-STATE.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) |
| [UCIE-PM](IP-UCIE-PM.md) | L1·L2 진입과 거절 | unassessed | [조건부](V-UCIE-PM.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
| [UCIE-PARITY](IP-UCIE-PARITY.md) | 실시간 패리티 시험 | unassessed | [조건부](V-UCIE-PARITY.md) | [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) |
