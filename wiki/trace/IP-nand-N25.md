# Reject addresses outside the flash array

**Micro Architecture Planning** · [MA-CORE · NAND geometry adapter](../microarchitecture/MA-CORE.md)

`IP-nand-N25` · [Guide](../guide.md) · [Design status](../../index.html)

Exercise the last valid block and the first invalid one. Invalid requests must never reach a real block.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N25)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → IP-nand-N25 → [V-nand-N25](V-nand-N25.md)

Physical design · [media](PNR-media.md)

## Source and acceptance

[hbf_die.md L43](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L43) · [hbf_read.md L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L72)

Review the [subsystem test](SS-MEDIA.md) and [Needs evidence](V-nand-N25.md) for this requirement.

## 설계 기록 · 존재하지 않는 물리 블록 주소

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → `nand/N25` → [검증 gap](V-nand-N25.md)

## 판정할 조건

물리 블록 수가 2의 거듭제곱이 아닌 형상에서도 마지막 유효 주소만 허용하고 초과 주소는 다른 블록으로 접히지 않아야 한다.

## 출처

docs/design/hbf_die.md:43 · docs/design/hbf_read.md:72

## 구현 기준선

`partial` · 모델에서 100번 초과 검출만 확인했다. 기본 128블록에서는 100번이 정상이다.

- [rtl/hbf/hbf_channel.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_channel.sv#L139)
- [tb/hbf_boot/nand_full.sv L472](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/hbf_boot/nand_full.sv#L472)

## 추적

[시험·증거·보류 사유](V-nand-N25.md) → [media · 별도 판정](PNR-media.md)
