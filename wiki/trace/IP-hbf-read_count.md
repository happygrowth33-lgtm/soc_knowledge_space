# Warn when a block exceeds its read limit

**Micro Architecture Planning** · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`IP-hbf-read_count` · [Guide](../guide.md) · [Design status](../../index.html)

Count physical reads, check the warning threshold and verify how each counter changes after a refresh.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/read_count)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-hbf-read_count → [V-hbf-read_count](V-hbf-read_count.md)

Physical design · [hbf_blk](PNR-hbf_blk.md) · [hbf_mgt](PNR-hbf_mgt.md)

## Source and acceptance

[hbf_requirements.toml L148](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L148) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118)

Review the [subsystem test](SS-FTL.md) and [Passed](V-hbf-read_count.md) for this requirement.

## 설계 기록 · 블록별 읽기 횟수와 경고

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `need/read_count` → [검증 pass](V-hbf-read_count.md)

## 판정할 조건

실제 센스마다 횟수를 한 번 증가시키고 임계치를 낮춘 뒤 최대 64회 읽기 안에 초과를 보고한다. 임계치 전후의 경고와 포화·소거·재시작 처리 결과를 기준값과 비교한다.

## 출처

ontology/hbf_requirements.toml:148

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 15, 19, 106, 118

## 구현 기준선

`full` · 물리 블록별 카운터가 포화 증가하며 설정값에서 경고한다.

- [rtl/hbf/hbf_blk_rdc.sv L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L79)
- [rtl/hbf/hbf_blk_rdc.sv L82](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L82)
- [rtl/hbf/hbf_csr_regs.sv L229](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L229)

## 추적

[시험·증거·보류 사유](V-hbf-read_count.md) → [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)

## FW 레지스터

[RDLIM](../fw/registers.md#rdlim)
