# Start each power rail in the right order

**Micro Architecture Planning** · [MA-RAILS · Power sequencing](../microarchitecture/MA-RAILS.md)

`IP-sys-S01` · [Guide](../guide.md) · [Design status](../../index.html)

Measure the start of every voltage ramp relative to the other rails and reset signals.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S01)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → IP-sys-S01 → [V-sys-S01](V-sys-S01.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82)

Review the [subsystem test](SS-POWER.md) and [Needs evidence](V-sys-S01.md) for this requirement.

## 설계 기록 · 전원 인가 순서와 램프 시작

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → `sys/S01` → [검증 gap](V-sys-S01.md)

## 판정할 조건

VCCE 안정화와 VCCT 최소 DC 도달 후 100 µs 조건을 충족한 뒤 VPPH·VPPL을 올리고 전원 준비 전 리셋을 해제하지 않는다.

## 출처

HBF07.p082.b02.s01 · HBF07.p082.b05.s01 · HBF07.p082.b09.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 82

## 구현 기준선

`partial` · 논리 준비 신호는 있다. 실제 PMIC 시퀀스가 필요하다.

- [rtl/hbf/hbf_aon.sv L193](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L193)
- [rtl/hbf/hbf_base_die.sv L116](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L116)

## 추적

[시험·증거·보류 사유](V-sys-S01.md) → [package · 별도 판정](PNR-package.md)
