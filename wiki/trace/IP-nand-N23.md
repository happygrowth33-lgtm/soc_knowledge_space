# Keep factory-marked bad blocks out of service

**Micro Architecture Planning** · [MA-BLOCK · Bad-block retirement](../microarchitecture/MA-BLOCK.md) · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md)

`IP-nand-N23` · [Guide](../guide.md) · [Design status](../../index.html)

Mark a block as defective before startup and check that normal requests never select it.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N23)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → IP-nand-N23 → [V-nand-N23](V-nand-N23.md)

Physical design · [media](PNR-media.md)

## Source and acceptance

[hbf_die.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L77) · [hbf_die.md L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L78)

Review the [subsystem test](SS-MEDIA.md) and [Passed](V-nand-N23.md) for this requirement.

## 설계 기록 · 공장 불량 블록 접근 차단

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → `nand/N23` → [검증 pass](V-nand-N23.md)

## 판정할 조건

마크된 블록은 호스트에 할당하지 않고 프로그램·소거하지 않는다.

## 출처

docs/design/hbf_die.md:77 · docs/design/hbf_die.md:78

## 구현 기준선

`full` · 베이스 다이의 불량 블록 관리만 판정한다.

- [rtl/hbf/hbf_blk_eng.sv L153](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L153)
- [rtl/hbf/hbf_boot.sv L747](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L747)

## 추적

[시험·증거·보류 사유](V-nand-N23.md) → [media · 별도 판정](PNR-media.md)
