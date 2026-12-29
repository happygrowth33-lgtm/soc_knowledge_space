# Report erase counts and lifetime limits

**Micro Architecture Planning** · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`IP-nand-N38` · [Guide](../guide.md) · [Design status](../../index.html)

Compare the current, average and maximum program/erase counts against the reference counters.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N38)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-nand-N38 → [V-nand-N38](V-nand-N38.md)

Physical design · [hbf_blk](PNR-hbf_blk.md) · [hbf_mgt](PNR-hbf_mgt.md)

## Source and acceptance

[HBF 0.7.0 p.69](../../raw/hbf.pdf#page=69) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Review the [subsystem test](SS-FTL.md) and [Passed](V-nand-N38.md) for this requirement.

## 설계 기록 · 한계 및 평균 P/E 횟수 조회

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `nand/N38` → [검증 pass](V-nand-N38.md)

## 판정할 조건

0x144는 정격 MAXPEC, 0x148은 현재 AVGPEC를 표시한다.

## 출처

HBF07.p069.t01.r18 · HBF07.p069.t01.r19 · HBF07.p106.b02.s03

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 69, 106

## 구현 기준선

`full` · 레지스터 동작에 한정한다. 정격 자체는 제품별이다.

- [rtl/hbf/hbf_csr_regs.sv L280](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L280)
- [rtl/hbf/hbf_csr_regs.sv L281](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L281)

## 추적

[시험·증거·보류 사유](V-nand-N38.md) → [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)

## FW 레지스터

[MAXPEC](../fw/registers.md#maxpec) · [AVGPEC](../fw/registers.md#avgpec) · [PECNOW](../fw/registers.md#pecnow)

## 관련 신규 조건

[NAND-LIFE-01](IP-NAND-LIFE-01.md) · [NAND-LIFE-04](IP-NAND-LIFE-04.md)
