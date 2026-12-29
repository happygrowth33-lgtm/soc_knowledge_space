# Link management

`SS-LINKFW` · [Guide](../guide.md) · [Design status](../../index.html)

Identify standard and local registers. Test discovery, setup and recovery through firmware.

SoC requirement · [SOC-10](SOC-10.md)

| Requirement | Review |
| --- | --- |
| [Find out what the link actually supports](IP-UCIE-DISC.md) | [Blocked](V-UCIE-DISC.md) |
| [Read link status before issuing a command](IP-UCIE-CSR.md) | [Test planned](V-UCIE-CSR.md) |
| [Save the cause before clearing an interrupt](IP-UCIE-LOG.md) | [Test planned](V-UCIE-LOG.md) |
| [Advertise only the management features in use](IP-UCIE-MGMT.md) | [If selected](V-UCIE-MGMT.md) |
| [Distinguish throttling from emergency shutdown](IP-UCIE-POWER.md) | [If selected](V-UCIE-POWER.md) |
| [Discover optional PCIe control paths safely](IP-UCIE-ENUM.md) | [If selected](V-UCIE-ENUM.md) |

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
