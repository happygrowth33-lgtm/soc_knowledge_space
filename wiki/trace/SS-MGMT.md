# Device management

`SS-MGMT` · [Guide](../guide.md) · [Design status](../../index.html)

Expose settings, errors, interrupts and management commands to firmware.

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → SS-MGMT · [Open this subsystem](../../index.html#arch/SS-MGMT)

## Sources and test procedure

[HBF 0.7.0 p.65](../../raw/hbf.pdf#page=65) · [HBF 0.7.0 p.69](../../raw/hbf.pdf#page=69) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72)

**Test setup** · Walk the register map across both buses, including reset values, reserved bits, interrupt masks and a second event arriving during an acknowledgement.

**Pass criterion** · Every supported access matches the field definition. Writing one clears only handled ISTAT causes. Writing zero clears TMON.CES. A concurrent cause is retained.

**Save for review** · Register dump before and after access, mask history, IRQ trace and firmware transaction log

Example · [need/mmio](IP-hbf-mmio.md) → [Passed](V-hbf-mmio.md) → [hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## Baseline review · 8 requirements

5 need evidence · 3 passed

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [need/admin_feature](IP-hbf-admin_feature.md) | [hbf_requirements.toml L198](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L198) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [+1 more](IP-hbf-admin_feature.md) | A supported setting must read back correctly. Reject unsupported values and preserve the previous setting. | [Passed](V-hbf-admin_feature.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [need/admin_erase](IP-hbf-admin_erase.md) | [hbf_requirements.toml L204](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L204) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.45](../../raw/hbf.pdf#page=45) · [+2 more](IP-hbf-admin_erase.md) | Remove old data from the selected channel or zone. Check concurrent reads and verify that other regions remain unchanged. | [Passed](V-hbf-admin_erase.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [need/admin_log](IP-hbf-admin_log.md) | [hbf_requirements.toml L210](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L210) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.46](../../raw/hbf.pdf#page=46) · [+1 more](IP-hbf-admin_log.md) | Compare event counts and timestamps with the injected events. Check saturation, snapshots and clearing while traffic continues. | [Needs evidence](V-hbf-admin_log.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [need/admin_reg](IP-hbf-admin_reg.md) | [hbf_requirements.toml L229](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L229) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.45](../../raw/hbf.pdf#page=45) · [+4 more](IP-hbf-admin_reg.md) | Compare mainband and sideband access to the same register. Test read-only fields, invalid addresses and the always-on region. | [Needs evidence](V-hbf-admin_reg.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [need/mmio](IP-hbf-mmio.md) | [hbf_requirements.toml L241](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L241) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.65](../../raw/hbf.pdf#page=65) · [+13 more](IP-hbf-mmio.md) | Check register addresses, reset values, read and write permissions, reserved bits and side effects. | [Passed](V-hbf-mmio.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [need/irq](IP-hbf-irq.md) | [hbf_requirements.toml L259](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L259) · [HBF 0.7.0 p.55](../../raw/hbf.pdf#page=55) | Trigger each interrupt source alone and in combination. Check masking, clearing and events that arrive while firmware services the interrupt. | [Needs evidence](V-hbf-irq.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [need/admin_ucie](IP-hbf-admin_ucie.md) | [hbf_requirements.toml L223](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L223) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) | Inject flit errors, retries and retraining. Compare the hardware counters with the events observed on each channel. | [Needs evidence](V-hbf-admin_ucie.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed |
| [need/sideband](IP-hbf-sideband.md) | [hbf_requirements.toml L253](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L253) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [+2 more](IP-hbf-sideband.md) | Check the channel and address of every request. Return errors and completions in the right order and identify which side owns each mailbox. | [Needs evidence](V-hbf-sideband.md) | [hbf_sbreg](PNR-hbf_sbreg.md) · Block accepted<br>[hbf_sbreg_host](PNR-hbf_sbreg_host.md) · Block accepted |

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
