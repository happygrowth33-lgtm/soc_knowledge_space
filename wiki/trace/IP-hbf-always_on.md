# Keep essential registers available during power changes

**Micro Architecture Planning** · [MA-ADMIN · Management register file](../microarchitecture/MA-ADMIN.md)

`IP-hbf-always_on` · [Guide](../guide.md) · [Design status](../../index.html)

Read the always-on registers before and after power transitions. Check which values reset and which must survive.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/always_on)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → IP-hbf-always_on → [V-hbf-always_on](V-hbf-always_on.md)

Physical design · [hbf_die_aon](PNR-hbf_die_aon.md)

## Source and acceptance

[hbf_requirements.toml L247](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L247) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.65](../../raw/hbf.pdf#page=65) · [HBF 0.7.0 p.66](../../raw/hbf.pdf#page=66) · [HBF 0.7.0 p.67](../../raw/hbf.pdf#page=67) · [HBF 0.7.0 p.68](../../raw/hbf.pdf#page=68) · [HBF 0.7.0 p.69](../../raw/hbf.pdf#page=69) · [HBF 0.7.0 p.80](../../raw/hbf.pdf#page=80) · [HBF 0.7.0 p.84](../../raw/hbf.pdf#page=84)

Review the [subsystem test](SS-POWER.md) and [Needs evidence](V-hbf-always_on.md) for this requirement.

## 설계 기록 · 상시 전원 레지스터

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → `need/always_on` → [검증 gap](V-hbf-always_on.md)

## 판정할 조건

주 전원 전환 및 리셋 전후에 상시 전원 레지스터의 가용성, 전압 포인터와 유지·초기화 값을 비교한다.

## 출처

ontology/hbf_requirements.toml:247

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 42, 65, 66, 67, 68, 80, 84

## 구현 기준선

`full` · 주 전원과 분리된 전압 표와 준비 상태가 있다.

- [rtl/hbf/hbf_aon.sv L124](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L124)
- [rtl/hbf/hbf_aon.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L160)

## 추적

[시험·증거·보류 사유](V-hbf-always_on.md) → [hbf_die_aon · accepted](PNR-hbf_die_aon.md)
