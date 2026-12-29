# Refresh data before it becomes unreliable

**Micro Architecture Planning** · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`IP-hbf-refresh` · [Guide](../guide.md) · [Design status](../../index.html)

Trigger a rewrite at the read or retention limit. Verify data, counters and concurrent reads while the mapping changes.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/refresh)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-hbf-refresh → [V-hbf-refresh](V-hbf-refresh.md)

Physical design · [hbf_blk](PNR-hbf_blk.md) · [hbf_dat](PNR-hbf_dat.md)

## Source and acceptance

[hbf_requirements.toml L178](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L178) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118)

Review the [subsystem test](SS-FTL.md) and [Needs evidence](V-hbf-refresh.md) for this requirement.

## 설계 기록 · 보존을 위한 데이터 재기록

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `need/refresh` → [검증 gap](V-hbf-refresh.md)

## 판정할 조건

읽기 한도 또는 보존 시간에 따른 재기록 요청을 주입한다. 재기록 후 유효 데이터, 오류 보고, 카운터와 동시 읽기 결과를 대조한다.

## 출처

ontology/hbf_requirements.toml:178

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 15, 106, 118

## 관련 설계 노트

- [읽기 도중 매핑 변경과 쓰기 지연](../retry.md) · HBF p. 19, 41, 60

## 구현 기준선

`full` · 읽기 경고와 블록 재기록 작업 경로가 있다. 호스트가 재기록 시점을 정한다.

- [rtl/hbf/hbf_blk_eng.sv L876](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L876)
- [rtl/hbf/hbf_blk_rdc.sv L82](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L82)
- [rtl/hbf/hbf_wr_pln.sv L234](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L234)

## 추적

[시험·증거·보류 사유](V-hbf-refresh.md) → [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)

## FW 레지스터

[CTRL](../fw/registers.md#ctrl)
