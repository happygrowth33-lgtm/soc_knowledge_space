# Handle a missing or stale temperature reading

**Micro Architecture Planning** · [MA-THERM · Thermal rate control](../microarchitecture/MA-THERM.md) · [MA-TRIP · Emergency power shutdown](../microarchitecture/MA-TRIP.md)

`IP-sys-S14` · [Guide](../guide.md) · [Design status](../../index.html)

Stop a sensor or delay its updates and verify that the controller enters the specified safe state.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S14)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → IP-sys-S14 → [V-sys-S14](V-sys-S14.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [package](PNR-package.md)

## Source and acceptance

[HBF 0.7.0 p.21](../../raw/hbf.pdf#page=21)

Review the [subsystem test](SS-THERM.md) and [Needs evidence](V-sys-S14.md) for this requirement.

## 설계 기록 · 센서 고장과 갱신 지연 대응

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → `sys/S14` → [검증 gap](V-sys-S14.md)

## 판정할 조건

센서 단선·고정·만료가 과열을 숨기지 않으며 최대 안전 시간 내에 보수적인 제한 상태로 전환한다.

## 출처

HBF07.p021.b04.s01 · HBF07.p021.b04.s02

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 21

## 구현 기준선

`partial` · 샘플링 지연 관찰만 있다. 독립적인 센서 고장 진단이 필요하다.

- [rtl/hbf/hbf_aon.sv L183](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L183)
- [rtl/hbf/hbf_therm.sv L113](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L113)

## 추적

[시험·증거·보류 사유](V-sys-S14.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md) / [package · 별도 판정](PNR-package.md)
