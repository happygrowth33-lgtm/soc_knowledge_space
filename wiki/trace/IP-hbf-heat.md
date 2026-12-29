# Slow traffic as the stack heats up

**Micro Architecture Planning** · [MA-THERM · Thermal rate control](../microarchitecture/MA-THERM.md)

`IP-hbf-heat` · [Guide](../guide.md) · [Design status](../../index.html)

Check the rate limits, temperature thresholds and recovery behavior as the stack warms up and cools down.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/heat)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → IP-hbf-heat → [V-hbf-heat](V-hbf-heat.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [hbf_die_aon](PNR-hbf_die_aon.md)

## Source and acceptance

[hbf_requirements.toml L291](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L291) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.21](../../raw/hbf.pdf#page=21) · [HBF 0.7.0 p.77](../../raw/hbf.pdf#page=77) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.107](../../raw/hbf.pdf#page=107) · [HBF 0.7.0 p.108](../../raw/hbf.pdf#page=108)

Review the [subsystem test](SS-THERM.md) and [Needs evidence](V-hbf-heat.md) for this requirement.

## 설계 기록 · 온도 단계별 제어

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → `need/heat` → [검증 gap](V-hbf-heat.md)

## 판정할 조건

온도를 임계점 양쪽으로 움직여 정상·경미·심각·종료 단계와 복귀 히스테리시스, 허용 요청 및 경고를 확인한다.

## 출처

ontology/hbf_requirements.toml:291

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 15, 20, 21, 106, 107, 108

## 관련 설계 노트

- [SG3 목표와 NAND 병렬성 계산](../bandwidth.md) · HBF p. 16

## 구현 기준선

`full` · 온도 비교기와 단계별 서비스 제한 로직을 구현한다.

- [rtl/hbf/hbf_therm.sv L84](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L84)
- [rtl/hbf/hbf_therm.sv L89](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L89)
- [rtl/hbf/hbf_therm.sv L150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L150)

## 추적

[시험·증거·보류 사유](V-hbf-heat.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md)

## FW 레지스터

[BUCSTS](../fw/registers.md#bucsts) · [STAT](../fw/registers.md#stat) · [TTTEMP](../fw/registers.md#tttemp) · [THCFG](../fw/registers.md#thcfg) · [THPER](../fw/registers.md#thper) · [THGAP](../fw/registers.md#thgap) · [TEMP](../fw/registers.md#temp)

## 관련 신규 조건

[NAND-REF-03](IP-NAND-REF-03.md) · [NAND-LIFE-03](IP-NAND-LIFE-03.md) · [UCIE-POWER](IP-UCIE-POWER.md)
