# Keep both paths to a register consistent

**Micro Architecture Planning** · [MA-ADMIN · Management register file](../microarchitecture/MA-ADMIN.md) · [MA-ER-SEC · Management erase sequencer](../microarchitecture/MA-ER-SEC.md)

`IP-hbf-admin_reg` · [Guide](../guide.md) · [Design status](../../index.html)

Compare mainband and sideband access to the same register. Test read-only fields, invalid addresses and the always-on region.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/admin_reg)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → IP-hbf-admin_reg → [V-hbf-admin_reg](V-hbf-admin_reg.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md)

## Source and acceptance

[hbf_requirements.toml L229](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L229) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.45](../../raw/hbf.pdf#page=45) · [HBF 0.7.0 p.51](../../raw/hbf.pdf#page=51) · [HBF 0.7.0 p.52](../../raw/hbf.pdf#page=52) · [HBF 0.7.0 p.53](../../raw/hbf.pdf#page=53) · [HBF 0.7.0 p.69](../../raw/hbf.pdf#page=69)

Review the [subsystem test](SS-MGMT.md) and [Needs evidence](V-hbf-admin_reg.md) for this requirement.

## 설계 기록 · 메인밴드 레지스터 접근

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → `need/admin_reg` → [검증 gap](V-hbf-admin_reg.md)

## 판정할 조건

메인밴드 관리 명령과 사이드밴드에서 상시 전원·MMIO 레지스터를 대조하고 접근권한·읽기 전용·불법 주소 처리를 확인한다.

## 출처

ontology/hbf_requirements.toml:229

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 43, 51, 52, 53

## 구현 기준선

`full` · 메인밴드에서 0x20 접근과 레지스터 읽기·쓰기 허가를 처리한다.

- [rtl/hbf/hbf_csr.sv L397](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L397)
- [rtl/hbf/hbf_csr_regs.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L132)

## 추적

[시험·증거·보류 사유](V-hbf-admin_reg.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md)

## FW 레지스터

[ADMID](../fw/registers.md#admid)
