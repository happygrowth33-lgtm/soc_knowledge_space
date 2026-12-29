# Reject a map saved for another device layout

**Micro Architecture Planning** · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md)

`IP-nand-N14` · [Guide](../guide.md) · [Design status](../../index.html)

Change the geometry and confirm the boot path refuses the incompatible table.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N14)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → IP-nand-N14 → [V-nand-N14](V-nand-N14.md)

Physical design · [hbf_boot](PNR-hbf_boot.md)

## Source and acceptance

[hbf_boot.sv L16](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L16)

Review the [subsystem test](SS-BOOT.md) and [Passed](V-nand-N14.md) for this requirement.

## 설계 기록 · 다른 형상의 저장 표 거부

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → `nand/N14` → [검증 pass](V-nand-N14.md)

## 판정할 조건

버전 또는 형상이 다른 저장 표를 현재 장치에 적용하지 않고 외부 표 발견을 기록한다.

## 출처

rtl/hbf/hbf_boot.sv:16

## 구현 기준선

`full` · 버전·플레인·블록·예비 수를 비교한다.

- [rtl/hbf/hbf_boot.sv L694](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L694)
- [rtl/hbf/hbf_boot.sv L808](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L808)

## 추적

[시험·증거·보류 사유](V-nand-N14.md) → [hbf_boot · accepted](PNR-hbf_boot.md)
