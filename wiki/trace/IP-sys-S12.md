# Rebalance traffic limits after a channel reset

**Micro Architecture Planning** · [MA-THERM · Thermal rate control](../microarchitecture/MA-THERM.md)

`IP-sys-S12` · [Guide](../guide.md) · [Design status](../../index.html)

Reset one channel under load and verify the new allowance across the remaining channels.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/sys/S12)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → IP-sys-S12 → [V-sys-S12](V-sys-S12.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [hbf_die_aon](PNR-hbf_die_aon.md)

## Source and acceptance

[hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151)

Review the [subsystem test](SS-THERM.md) and [Passed](V-sys-S12.md) for this requirement.

## 설계 기록 · 채널 리셋 후 제한 비율 재균형

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → `sys/S12` → [검증 pass](V-sys-S12.md)

## 판정할 조건

경량 제한 중 한 채널 리셋 후 벤치의 마지막 관찰 구간에서 최대·최소 할당 비율 차이가 0.02 미만이고 최고 온도가 100°C 미만이다.

## 출처

docs/design/hbf_die.md:151

## 구현 기준선

`full` · 고정 벤치와 열 모델의 제어 응답만 확인한다.

- [rtl/hbf/hbf_therm.sv L150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L150)

## 추적

[시험·증거·보류 사유](V-sys-S12.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md)
