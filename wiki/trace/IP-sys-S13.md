# Shut down safely if cooling fails

**Micro Architecture Planning** · [MA-TRIP · Emergency power shutdown](../microarchitecture/MA-TRIP.md)

`IP-sys-S13` · [Guide](../guide.md) · [Design status](../../index.html)

Remove cooling under load and record the order of throttling, alarms and shutdown.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S13)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → IP-sys-S13 → [V-sys-S13](V-sys-S13.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [package](PNR-package.md)

## Source and acceptance

[HBF 0.7.0 p.107](../../raw/hbf.pdf#page=107)

Review the [subsystem test](SS-THERM.md) and [Needs evidence](V-sys-S13.md) for this requirement.

## 설계 기록 · 냉각 상실 시 패키지 안전 종료

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → `sys/S13` → [검증 gap](V-sys-S13.md)

## 판정할 조건

과열 경보 뒤에도 온도가 상승하면 트래픽이 안전하게 종료되고 호스트에서 링크 오류와 종료 원인을 식별할 수 있어야 한다.

## 출처

HBF07.p107.b04.s01 · HBF07.p107.b05.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 107

## 구현 기준선

`partial` · 열 제어기 단독의 폐루프 결과만 있다. 호스트와 실제 적층까지 연결해야 한다.

- [rtl/hbf/hbf_aon.sv L193](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L193)
- [rtl/hbf/hbf_therm.sv L112](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L112)

## 추적

[시험·증거·보류 사유](V-sys-S13.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md) / [package · 별도 판정](PNR-package.md)
