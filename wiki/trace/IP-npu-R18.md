# Meet the synthesis clock targets

**Micro Architecture Planning** · [MA-STA · Clock and reset crossings](../microarchitecture/MA-STA.md)

`IP-npu-R18` · [Guide](../guide.md) · [Design status](../../index.html)

Check each required block at 1.15 GHz or above and the controller at 500 MHz or above under typical pre-route conditions.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R18)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → IP-npu-R18 → [V-npu-R18](V-npu-R18.md)

Physical design · [attn_tile](PNR-attn_tile.md) · [system](PNR-system.md)

## Source and acceptance

[soc.md L35](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L35)

Review the [subsystem test](SS-NOC.md) and [Needs evidence](V-npu-R18.md) for this requirement.

## 설계 기록 · 합성 후 블록·컨트롤러 주파수

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → `npu/R18` → [검증 gap](V-npu-R18.md)

## 판정할 조건

전 대상 블록의 배선 제외 TT 합성 결과가 각각 ≥1.15 GHz, 제어기는 ≥500 MHz여야 한다. 누락된 블록이 있으면 보류한다.

## 출처

docs/design/soc.md:35

## 구현 기준선

`partial` · 일부 블록의 합성 결과가 있다. 전체 하드 블록 목록의 동일 코너 결과는 확보되지 않았다.

- [flow/synth_sta.sh L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/flow/synth_sta.sh#L1)
- [rtl/attn/attn_tile.sv L20](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/attn/attn_tile.sv#L20)
- [rtl/soc/ctl_tile.sv L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ctl_tile.sv#L92)

## 추적

[시험·증거·보류 사유](V-npu-R18.md) → [attn_tile · wires drawn](PNR-attn_tile.md) / [system · 별도 판정](PNR-system.md)
