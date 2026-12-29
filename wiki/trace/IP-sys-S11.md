# Apply the configured thermal limits on time

**Micro Architecture Planning** · [MA-THERM · Thermal rate control](../microarchitecture/MA-THERM.md)

`IP-sys-S11` · [Guide](../guide.md) · [Design status](../../index.html)

Compare the calculated traffic allowance and update interval with the programmed settings.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/sys/S11)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → IP-sys-S11 → [V-sys-S11](V-sys-S11.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [hbf_die_aon](PNR-hbf_die_aon.md)

## Source and acceptance

[hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151)

Review the [subsystem test](SS-THERM.md) and [Passed](V-sys-S11.md) for this requirement.

## 설계 기록 · 제한 비율 계산과 제어 주기

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → `sys/S11` → [검증 pass](V-sys-S11.md)

## 판정할 조건

온도 제한기의 누산·출력 비율이 기준 계산과 같고 제어 주기 변경 중 이중 갱신이 발생하지 않는다.

## 출처

docs/design/hbf_die.md:151

## 구현 기준선

`full` · 레지스터와 제어기 산술 검증이다.

- [rtl/hbf/hbf_therm.sv L105](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L105)
- [rtl/hbf/hbf_therm.sv L150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L150)

## 추적

[시험·증거·보류 사유](V-sys-S11.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md)

## FW 레지스터

[TTTEMP](../fw/registers.md#tttemp) · [THCFG](../fw/registers.md#thcfg) · [THPER](../fw/registers.md#thper) · [THGAP](../fw/registers.md#thgap) · [TEMP](../fw/registers.md#temp)
