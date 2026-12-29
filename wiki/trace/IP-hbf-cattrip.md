# Latch a critical temperature alarm

**Micro Architecture Planning** · [MA-THERM · Thermal rate control](../microarchitecture/MA-THERM.md) · [MA-TRIP · Emergency power shutdown](../microarchitecture/MA-TRIP.md)

`IP-hbf-cattrip` · [Guide](../guide.md) · [Design status](../../index.html)

Overheat the base and core dies separately. Check when the alarm rises, how long it stays active and how reset clears it.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/cattrip)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → IP-hbf-cattrip → [V-hbf-cattrip](V-hbf-cattrip.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [hbf_die_aon](PNR-hbf_die_aon.md)

## Source and acceptance

[hbf_requirements.toml L297](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L297) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.21](../../raw/hbf.pdf#page=21) · [HBF 0.7.0 p.73](../../raw/hbf.pdf#page=73) · [HBF 0.7.0 p.84](../../raw/hbf.pdf#page=84) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Review the [subsystem test](SS-THERM.md) and [Needs evidence](V-hbf-cattrip.md) for this requirement.

## 설계 기록 · 과열 경보와 상태 유지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → `need/cattrip` → [검증 gap](V-hbf-cattrip.md)

## 판정할 조건

베이스 및 코어 다이 센서를 각각 초과시켜 CATTRIP 발생, 유지, 초기화 및 리셋 해제 직후의 LOW 구간을 확인한다.

## 출처

ontology/hbf_requirements.toml:297

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 15, 20, 21, 84

## 구현 기준선

`partial` · 온도 입력의 경보 출력이 있다. 코어 다이 센서에서 해당 입력까지의 연결은 확인되지 않았다.

- [rtl/hbf/hbf_aon.sv L193](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L193)
- [rtl/hbf/hbf_therm.sv L89](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L89)

## 추적

[시험·증거·보류 사유](V-hbf-cattrip.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md)

## FW 레지스터

[TMON](../fw/registers.md#tmon)

## 관련 신규 조건

[NAND-LIFE-03](IP-NAND-LIFE-03.md) · [UCIE-POWER](IP-UCIE-POWER.md)
