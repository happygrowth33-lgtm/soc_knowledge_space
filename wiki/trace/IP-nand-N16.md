# Handle a failed metadata write during boot

**Micro Architecture Planning** · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md)

`IP-nand-N16` · [Guide](../guide.md) · [Design status](../../index.html)

Isolate the failed block and protect the last usable copy of the mapping.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N16)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → IP-nand-N16 → [V-nand-N16](V-nand-N16.md)

Physical design · [hbf_boot](PNR-hbf_boot.md)

## Source and acceptance

[hbf_boot.sv L12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L12)

Review the [subsystem test](SS-BOOT.md) and [Passed](V-nand-N16.md) for this requirement.

## 설계 기록 · 부팅 표 기록 실패 블록 격리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → `nand/N16` → [검증 pass](V-nand-N16.md)

## 판정할 조건

사본 첫 페이지나 마지막 페이지의 프로그램 실패를 기록하고 결함 블록을 다시 사용하지 않는다.

## 출처

rtl/hbf/hbf_boot.sv:12

## 구현 기준선

`full` · 표 기록 실패가 V_FAIL로 전달된다.

- [rtl/hbf/hbf_boot.sv L560](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L560)
- [rtl/hbf/hbf_boot.sv L584](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L584)

## 추적

[시험·증거·보류 사유](V-nand-N16.md) → [hbf_boot · accepted](PNR-hbf_boot.md)
