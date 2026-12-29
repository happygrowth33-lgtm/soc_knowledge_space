# Erase exactly the requested region

**Micro Architecture Planning** · [MA-ER-SEC · Management erase sequencer](../microarchitecture/MA-ER-SEC.md) · [MA-UPDATE · Firmware and data protection](../microarchitecture/MA-UPDATE.md)

`IP-hbf-admin_erase` · [Guide](../guide.md) · [Design status](../../index.html)

Remove old data from the selected channel or zone. Check concurrent reads and verify that other regions remain unchanged.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/admin_erase)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → IP-hbf-admin_erase → [V-hbf-admin_erase](V-hbf-admin_erase.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md)

## Source and acceptance

[hbf_requirements.toml L204](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L204) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.45](../../raw/hbf.pdf#page=45) · [HBF 0.7.0 p.46](../../raw/hbf.pdf#page=46) · [HBF 0.7.0 p.124](../../raw/hbf.pdf#page=124)

Review the [subsystem test](SS-MGMT.md) and [Passed](V-hbf-admin_erase.md) for this requirement.

## 설계 기록 · 보안 소거

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → `need/admin_erase` → [검증 pass](V-hbf-admin_erase.md)

## 판정할 조건

지정 채널·영역의 소거 범위, 동시 읽기 처리와 완료 상태를 확인한다. 지워야 할 기존 데이터가 남거나 다른 채널이 변하면 실패다.

## 출처

ontology/hbf_requirements.toml:204

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 43, 45, 46

## 구현 기준선

`full` · 소거 명령을 채널 작업으로 전달한다. CT 00·01의 범위는 저장소의 채널 단위 해석을 적용한다.

- [rtl/hbf/hbf_csr.sv L361](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L361)
- [rtl/hbf/hbf_csr_job.sv L147](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_job.sv#L147)

## 추적

[시험·증거·보류 사유](V-hbf-admin_erase.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md)

## FW 레지스터

[JOB](../fw/registers.md#job) · [JOBZ](../fw/registers.md#jobz)
