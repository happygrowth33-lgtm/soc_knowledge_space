# Read back the features firmware selects

**Micro Architecture Planning** · [MA-ADMIN · Management register file](../microarchitecture/MA-ADMIN.md)

`IP-hbf-admin_feature` · [Guide](../guide.md) · [Design status](../../index.html)

A supported setting must read back correctly. Reject unsupported values and preserve the previous setting.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/admin_feature)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → IP-hbf-admin_feature → [V-hbf-admin_feature](V-hbf-admin_feature.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md)

## Source and acceptance

[hbf_requirements.toml L198](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L198) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.44](../../raw/hbf.pdf#page=44)

Review the [subsystem test](SS-MGMT.md) and [Passed](V-hbf-admin_feature.md) for this requirement.

## 설계 기록 · 기능 설정과 조회

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → `need/admin_feature` → [검증 pass](V-hbf-admin_feature.md)

## 판정할 조건

지원 기능마다 설정한 값을 다시 읽어 일치시킨다. 예약 필드와 미지원 값은 지정 오류를 반환하고 기존 설정을 유지한다.

## 출처

ontology/hbf_requirements.toml:198

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 42, 43, 44

## 구현 기준선

`full` · Set Feature와 Get Feature를 분리 디코딩한다.

- [rtl/hbf/hbf_csr.sv L349](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L349)
- [rtl/hbf/hbf_csr.sv L355](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L355)

## 추적

[시험·증거·보류 사유](V-hbf-admin_feature.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md)

## 관련 신규 조건

[UCIE-MGMT](IP-UCIE-MGMT.md)
