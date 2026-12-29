# Keep the critical alarm active until it is safe to clear

**Micro Architecture Planning** · [MA-THERM · Thermal rate control](../microarchitecture/MA-THERM.md)

`IP-sys-S10` · [Guide](../guide.md) · [Design status](../../index.html)

Trip the alarm at each sensor and check the latch and release behavior around reset.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/sys/S10)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → IP-sys-S10 → [V-sys-S10](V-sys-S10.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [hbf_die_aon](PNR-hbf_die_aon.md)

## Source and acceptance

[hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151) · [HBF 0.7.0 p.107](../../raw/hbf.pdf#page=107)

Review the [subsystem test](SS-THERM.md) and [Passed](V-sys-S10.md) for this requirement.

## 설계 기록 · 과열 경보 유지와 해제

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → `sys/S10` → [검증 pass](V-sys-S10.md)

## 판정할 조건

짧은 CATTRIP도 TMON.CES에 기록하고 호스트가 해제하거나 전원을 내리기 전에는 리셋해도 보존한다.

## 출처

HBF07.p107.b01.s04 · docs/design/hbf_die.md:151

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 107

## 구현 기준선

`full` · 채널의 상태 보존만 판정한다. 센서부터 패키지 핀까지는 별도다.

- [rtl/hbf/hbf_csr_regs.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L196)
- [rtl/hbf/hbf_therm.sv L113](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L113)

## 추적

[시험·증거·보류 사유](V-sys-S10.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md)
