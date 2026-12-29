# Measure junction temperature accurately

**Micro Architecture Planning** · [MA-THERM · Thermal rate control](../microarchitecture/MA-THERM.md)

`IP-sys-S08` · [Guide](../guide.md) · [Design status](../../index.html)

Compare sensor values with a calibrated reference across the supported operating range.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S08)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → IP-sys-S08 → [V-sys-S08](V-sys-S08.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [hbf_die_aon](PNR-hbf_die_aon.md)

## Source and acceptance

[HBF 0.7.0 p.100](../../raw/hbf.pdf#page=100) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Review the [subsystem test](SS-THERM.md) and [Needs evidence](V-sys-S08.md) for this requirement.

## 설계 기록 · 동작 접합온도와 센서 판독

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → `sys/S08` → [검증 gap](V-sys-S08.md)

## 판정할 조건

0~105°C 동작 구간에서 베이스와 코어의 접합온도를 승인 오차 안에서 보고하고 IEEE 1500으로 읽을 수 있어야 한다.

## 출처

HBF07.p106.b03.s01 · HBF07.p106.b03.s02 · HBF07.p100.t01.r01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 100, 106

## 구현 기준선

`partial` · 온도 코드 입력은 있다. 센서 보정 자료와 IEEE 1500 판독이 남았다.

- [rtl/hbf/hbf_aon.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L132)
- [rtl/hbf/hbf_base_die.sv L51](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L51)

## 추적

[시험·증거·보류 사유](V-sys-S08.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md)
