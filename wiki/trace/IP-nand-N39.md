# Refresh a block before repeated reads damage it

**Micro Architecture Planning** · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`IP-nand-N39` · [Guide](../guide.md) · [Design status](../../index.html)

Track reads per physical block and verify that a refresh starts before the safe limit.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N39)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-nand-N39 → [V-nand-N39](V-nand-N39.md)

Physical design · [hbf_blk](PNR-hbf_blk.md) · [hbf_mgt](PNR-hbf_mgt.md)

## Source and acceptance

[HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Review the [subsystem test](SS-FTL.md) and [Passed](V-nand-N39.md) for this requirement.

## 설계 기록 · 리프레시용 물리 블록 읽기 횟수

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `nand/N39` → [검증 pass](V-nand-N39.md)

## 판정할 조건

센스마다 해당 블록을 한 번 증가시키고 재기록하면 초기화한다. 호스트 조회 값과 한계 초과 표시는 이력과 일치해야 한다.

## 출처

HBF07.p019.b13.s01

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 19

## 구현 기준선

`full` · 블록별 계산과 경고다. 물리적 읽기 교란 임계값은 별도다.

- [rtl/hbf/hbf_blk_rdc.sv L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L79)
- [rtl/hbf/hbf_blk_rdc.sv L82](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L82)

## 추적

[시험·증거·보류 사유](V-nand-N39.md) → [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)

## FW 레지스터

[RDLIM](../fw/registers.md#rdlim)

## 관련 신규 조건

[NAND-LIFE-01](IP-NAND-LIFE-01.md)
