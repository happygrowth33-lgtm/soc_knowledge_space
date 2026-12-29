# Link management

`SS-LINKFW` · [Guide](../guide.md) · [Design status](../../index.html)

Identify standard and local registers. Test discovery, setup and recovery through firmware.

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → SS-LINKFW · [Open this subsystem](../../index.html#arch/SS-LINKFW)

## Sources and test procedure

[UCIe 3.0 §9.5 · PDF p.462](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3 · PDF p.482](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.65](../../raw/hbf.pdf#page=65)

**Test setup** · Inject simultaneous link errors and a thermal event. Mask one cause, trigger counter rollover and read the log before clearing the interrupt.

**Pass criterion** · Firmware identifies the channel, event order and affected operation. It clears only handled events, reports lost entries and exposes only supported features.

**Save for review** · Register-to-standard mapping, timestamped event log, masks, counter rollover and recovery record

Example · [UCIE-LOG](IP-UCIE-LOG.md) → [Test planned](V-UCIE-LOG.md) → [npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree) / [software](PNR-software.md) · Not applicable

## Proposed tests · 6 requirements

1 blocked · 3 conditional · 2 planned

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [UCIE-DISC](IP-UCIE-DISC.md) | [UCIe 3.0 §9.0 · PDF p.456](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.1 · PDF p.456](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.2 · PDF p.457](https://www.uciexpress.org/3-0-spec-download) · [+11 more](IP-UCIE-DISC.md) | Compare the reported link capability with the format both ends selected. Confirm how firmware reaches the standard registers from the local address map. | [Blocked](V-UCIE-DISC.md) | [npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree)<br>[software](PNR-software.md) · Not applicable |
| [UCIE-CSR](IP-UCIE-CSR.md) | [UCIe 3.0 §9.5.1.5 · PDF p.468](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.23 · PDF p.493](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.24 · PDF p.495](https://www.uciexpress.org/3-0-spec-download) · [+3 more](IP-UCIE-CSR.md) | Check the channel connection at 0x8000. At 0x8004 distinguish ready, down, error, busy and the last response before using the data. | [Test planned](V-UCIE-CSR.md) | [npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree)<br>[software](PNR-software.md) · Not applicable |
| [UCIE-LOG](IP-UCIE-LOG.md) | [UCIe 3.0 §9.5.3.2 · PDF p.482](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.3 · PDF p.483](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.4 · PDF p.484](https://www.uciexpress.org/3-0-spec-download) · [+7 more](IP-UCIE-LOG.md) | Capture the channel, timestamp, header and PHY error details. Check simultaneous interrupts, masked events and counter rollover. | [Test planned](V-UCIE-LOG.md) | [npu_link_host](PNR-npu_link_host.md) · Not run (previously clock tree)<br>[software](PNR-software.md) · Not applicable |
| [UCIE-MGMT](IP-UCIE-MGMT.md) | [UCIe 3.0 §2.5 · PDF p.57](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.8 · PDF p.182](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §7.1.2.4 · PDF p.291](https://www.uciexpress.org/3-0-spec-download) · [+6 more](IP-UCIE-MGMT.md) | Check which management, debug and early download paths are present. Unsupported requests must leave the link and device state unchanged. | [If selected](V-UCIE-MGMT.md) | [optional](PNR-optional.md) · Unassigned<br>[software](PNR-software.md) · Not applicable |
| [UCIE-POWER](IP-UCIE-POWER.md) | [UCIe 3.0 §8.4 · PDF p.412](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §8.4.2.1 · PDF p.418](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §8.4.2.2 · PDF p.437](https://www.uciexpress.org/3-0-spec-download) | If enabled, trigger each response and check how firmware records, limits and restores traffic during a thermal event. | [If selected](V-UCIE-POWER.md) | [hbf_mgt](PNR-hbf_mgt.md) · Not run (previously block accepted)<br>[optional](PNR-optional.md) · Unassigned |
| [UCIE-ENUM](IP-UCIE-ENUM.md) | [UCIe 3.0 §9.4 · PDF p.459](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.1 · PDF p.462](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.2 · PDF p.480](https://www.uciexpress.org/3-0-spec-download) · [+6 more](IP-UCIE-ENUM.md) | Check the register locations and interrupts for the chosen enumeration scheme. Firmware must never write through a missing capability. | [If selected](V-UCIE-ENUM.md) | [optional](PNR-optional.md) · Unassigned<br>[software](PNR-software.md) · Not applicable |

## 설계 기록 · 링크 FW와 관리 기능

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → SS-LINKFW

표준 레지스터와 로컬 주소 공간을 구분하고 발견·초기화·오류 처리·선택 관리 기능을 시험한다.

6건 · 시험 예정 2 · 조건부 3 · 차단 1

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-DISC](IP-UCIE-DISC.md) | Streaming 소프트웨어 발견 경로 | unassessed | [차단](V-UCIE-DISC.md) | [npu_link_host · not_run](PNR-npu_link_host.md) / [software · not_applicable](PNR-software.md) |
| [UCIE-CSR](IP-UCIE-CSR.md) | 링크 제어와 원인 캡처 | unassessed | [시험 예정](V-UCIE-CSR.md) | [npu_link_host · not_run](PNR-npu_link_host.md) / [software · not_applicable](PNR-software.md) |
| [UCIE-LOG](IP-UCIE-LOG.md) | 오류 분류·원인 보존과 IRQ | unassessed | [시험 예정](V-UCIE-LOG.md) | [npu_link_host · not_run](PNR-npu_link_host.md) / [software · not_applicable](PNR-software.md) |
| [UCIE-MGMT](IP-UCIE-MGMT.md) | 관리 프로토콜과 UDA 선택 | unassessed | [조건부](V-UCIE-MGMT.md) | [optional · unallocated](PNR-optional.md) / [software · not_applicable](PNR-software.md) |
| [UCIE-POWER](IP-UCIE-POWER.md) | 고속 제한과 비상 종료 선택 | unassessed | [조건부](V-UCIE-POWER.md) | [hbf_mgt · not_run](PNR-hbf_mgt.md) / [optional · unallocated](PNR-optional.md) |
| [UCIE-ENUM](IP-UCIE-ENUM.md) | 선택 열거·인터럽트와 UEDT | unassessed | [조건부](V-UCIE-ENUM.md) | [optional · unallocated](PNR-optional.md) / [software · not_applicable](PNR-software.md) |
