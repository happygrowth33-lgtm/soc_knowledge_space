# Device management

`SS-MGMT` · [Guide](../guide.md) · [Design status](../../index.html)

Expose settings, errors, interrupts and management commands to firmware.

SoC requirement · [SOC-06](SOC-06.md)

| Requirement | Review |
| --- | --- |
| [Read back the features firmware selects](IP-hbf-admin_feature.md) | [Passed](V-hbf-admin_feature.md) |
| [Erase exactly the requested region](IP-hbf-admin_erase.md) | [Passed](V-hbf-admin_erase.md) |
| [Keep accurate health and error logs](IP-hbf-admin_log.md) | [Needs evidence](V-hbf-admin_log.md) |
| [Keep both paths to a register consistent](IP-hbf-admin_reg.md) | [Needs evidence](V-hbf-admin_reg.md) |
| [Let firmware configure and inspect each channel](IP-hbf-mmio.md) | [Passed](V-hbf-mmio.md) |
| [Notify the host when a channel needs attention](IP-hbf-irq.md) | [Needs evidence](V-hbf-irq.md) |
| [Count link errors on the right channel](IP-hbf-admin_ucie.md) | [Needs evidence](V-hbf-admin_ucie.md) |
| [Read and write registers over the sideband](IP-hbf-sideband.md) | [Needs evidence](V-hbf-sideband.md) |

## 설계 기록 · 관리와 레지스터

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → SS-MGMT

관리 명령, 설정, 오류 로그, 인터럽트와 사이드밴드의 가시성을 검증한다.

8건 · gap 5 · pass 3

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/admin_feature](IP-hbf-admin_feature.md) | 기능 설정과 조회 | full | [pass](V-hbf-admin_feature.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/admin_erase](IP-hbf-admin_erase.md) | 보안 소거 | full | [pass](V-hbf-admin_erase.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/admin_log](IP-hbf-admin_log.md) | 상태와 오류 로그 | full | [gap](V-hbf-admin_log.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/admin_reg](IP-hbf-admin_reg.md) | 메인밴드 레지스터 접근 | full | [gap](V-hbf-admin_reg.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/mmio](IP-hbf-mmio.md) | 채널 제어와 상태 레지스터 | full | [pass](V-hbf-mmio.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/irq](IP-hbf-irq.md) | 호스트 인터럽트 | full | [gap](V-hbf-irq.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/admin_ucie](IP-hbf-admin_ucie.md) | UCIe 오류 카운터 | partial | [gap](V-hbf-admin_ucie.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) |
| [need/sideband](IP-hbf-sideband.md) | UCIe 사이드밴드 레지스터 접근 | partial | [gap](V-hbf-sideband.md) | [hbf_sbreg · accepted](PNR-hbf_sbreg.md) / [hbf_sbreg_host · accepted](PNR-hbf_sbreg_host.md) |
