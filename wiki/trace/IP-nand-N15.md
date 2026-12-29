# Ignore an incomplete shutdown record

**Micro Architecture Planning** · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md)

`IP-nand-N15` · [Guide](../guide.md) · [Design status](../../index.html)

Interrupt the save at each step. On restart, use only a complete, valid copy.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N15)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → IP-nand-N15 → [V-nand-N15](V-nand-N15.md)

Physical design · [hbf_boot](PNR-hbf_boot.md)

## Source and acceptance

[hbf_boot.sv L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L10) · [hbf_boot.sv L16](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L16)

Review the [subsystem test](SS-BOOT.md) and [Passed](V-nand-N15.md) for this requirement.

## 설계 기록 · 불완전한 안전 종료 사본 배제

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → `nand/N15` → [검증 pass](V-nand-N15.md)

## 판정할 조건

일부만 기록된 종료 사본을 정상 완료로 채택하지 않아야 한다.

## 출처

rtl/hbf/hbf_boot.sv:10 · rtl/hbf/hbf_boot.sv:16

## 구현 기준선

`full` · 사본 유효성 및 완료 마커를 점검한다.

- [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448)
- [rtl/hbf/hbf_boot.sv L599](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L599)

## 추적

[시험·증거·보류 사유](V-nand-N15.md) → [hbf_boot · accepted](PNR-hbf_boot.md)

## 관련 신규 조건

[NAND-LIFE-02](IP-NAND-LIFE-02.md)
