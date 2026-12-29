# Change the traffic rate at the right temperature

**Micro Architecture Planning** · [MA-THERM · Thermal rate control](../microarchitecture/MA-THERM.md)

`IP-sys-S09` · [Guide](../guide.md) · [Design status](../../index.html)

Cross each threshold in both directions and verify the selected thermal state and recovery point.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/sys/S09)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → IP-sys-S09 → [V-sys-S09](V-sys-S09.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [hbf_die_aon](PNR-hbf_die_aon.md)

## Source and acceptance

[HBF 0.7.0 p.107](../../raw/hbf.pdf#page=107) · [HBF 0.7.0 p.108](../../raw/hbf.pdf#page=108)

Review the [subsystem test](SS-THERM.md) and [Passed](V-sys-S09.md) for this requirement.

## 설계 기록 · 온도 경계의 스로틀 상태 전이

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → `sys/S09` → [검증 pass](V-sys-S09.md)

## 판정할 조건

정상·경량·심한 제한 상태가 온도 상승과 하강 문턱에 맞게 전환되고 모드별 허용 비트가 독립 동작한다.

## 출처

HBF07.p107.b02.s01 · HBF07.p108.b05.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 107, 108

## 구현 기준선

`full` · 온도 입력 이후의 제어 RTL을 판정한다.

- [rtl/hbf/hbf_therm.sv L105](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L105)
- [rtl/hbf/hbf_therm.sv L109](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L109)

## 추적

[시험·증거·보류 사유](V-sys-S09.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md)

## FW 레지스터

[TTTEMP](../fw/registers.md#tttemp) · [THCFG](../fw/registers.md#thcfg) · [THPER](../fw/registers.md#thper) · [THGAP](../fw/registers.md#thgap) · [TEMP](../fw/registers.md#temp)
