# Spread erase cycles across blocks

**Micro Architecture Planning** · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`IP-hbf-wear` · [Guide](../guide.md) · [Design status](../../index.html)

Check automatic, host-managed and disabled wear leveling. Every valid address must still return the same data after a move.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/wear)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-hbf-wear → [V-hbf-wear](V-hbf-wear.md)

Physical design · [hbf_blk](PNR-hbf_blk.md) · [hbf_mgt](PNR-hbf_mgt.md)

## Source and acceptance

[hbf_requirements.toml L166](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L166) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [HBF 0.7.0 p.76](../../raw/hbf.pdf#page=76) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.117](../../raw/hbf.pdf#page=117) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118)

Review the [subsystem test](SS-FTL.md) and [Needs evidence](V-hbf-wear.md) for this requirement.

## 설계 기록 · 마모 평준화

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `need/wear` → [검증 gap](V-hbf-wear.md)

## 판정할 조건

자동·호스트 주도·비활성 설정별로 이동 허용 여부와 소거 횟수를 검증한다. 이동 후 전 주소의 데이터가 보존돼야 한다.

## 출처

ontology/hbf_requirements.toml:166

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 106, 117, 118

## 구현 기준선

`full` · 호스트 주도 모드와 소거 횟수 집계를 구현한다.

- [rtl/hbf/hbf_blk_eng.sv L876](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L876)
- [rtl/hbf/hbf_blk_eng.sv L1201](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1201)

## 추적

[시험·증거·보류 사유](V-hbf-wear.md) → [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)

## FW 레지스터

[MAXPEC](../fw/registers.md#maxpec) · [AVGPEC](../fw/registers.md#avgpec) · [PECNOW](../fw/registers.md#pecnow)
