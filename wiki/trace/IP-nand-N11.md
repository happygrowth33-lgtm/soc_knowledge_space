# Build the first map from factory bad-block marks

**Micro Architecture Planning** · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md)

`IP-nand-N11` · [Guide](../guide.md) · [Design status](../../index.html)

Read factory marks and confirm that the initial mapping never assigns a defective block.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N11)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → IP-nand-N11 → [V-nand-N11](V-nand-N11.md)

Physical design · [hbf_boot](PNR-hbf_boot.md)

## Source and acceptance

[hbf_die.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L77) · [hbf_die.md L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L78)

Review the [subsystem test](SS-BOOT.md) and [Passed](V-nand-N11.md) for this requirement.

## 설계 기록 · 공장 불량 마크에서 초기 매핑 생성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → `nand/N11` → [검증 pass](V-nand-N11.md)

## 판정할 조건

공장 불량 마크를 반영한 표를 만들고 초기 사본 두 개의 내용을 기준 표와 일치시킨다.

## 출처

docs/design/hbf_die.md:77 · docs/design/hbf_die.md:78

## 구현 기준선

`full` · 불량 마크 스캔과 표 재구성이 구현돼 있다.

- [rtl/hbf/hbf_boot.sv L740](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L740)
- [rtl/hbf/hbf_boot.sv L747](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L747)

## 추적

[시험·증거·보류 사유](V-nand-N11.md) → [hbf_boot · accepted](PNR-hbf_boot.md)
