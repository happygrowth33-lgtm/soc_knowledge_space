# Change the wear-leveling policy safely

**Micro Architecture Planning** · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`IP-nand-N37` · [Guide](../guide.md) · [Design status](../../index.html)

Switch modes while the device is active. Check that only permitted moves occur and data remains intact.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N37)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-nand-N37 → [V-nand-N37](V-nand-N37.md)

Physical design · [hbf_blk](PNR-hbf_blk.md) · [hbf_mgt](PNR-hbf_mgt.md)

## Source and acceptance

[hbf_die.md L52](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L52)

Review the [subsystem test](SS-FTL.md) and [Passed](V-nand-N37.md) for this requirement.

## 설계 기록 · 마모 분산 모드 전환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `nand/N37` → [검증 pass](V-nand-N37.md)

## 판정할 조건

자동 모드는 최소 소거 횟수의 가용 블록을 고르고 호스트 모드는 지정 블록을 유지한다. 예약 모드는 거부한다.

## 출처

docs/design/hbf_die.md:52

## 구현 기준선

`full` · 불량 등 예외는 블록 교체 조건에서 판정한다.

- [rtl/hbf/hbf_blk_eng.sv L876](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L876)
- [rtl/hbf/hbf_blk_eng.sv L955](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L955)

## 추적

[시험·증거·보류 사유](V-nand-N37.md) → [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)
