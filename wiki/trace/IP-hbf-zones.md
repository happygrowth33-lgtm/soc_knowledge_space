# Swap zones without mixing up their data

**Micro Architecture Planning** · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`IP-hbf-zones` · [Guide](../guide.md) · [Design status](../../index.html)

Check addresses, data and erase counts after a swap. Reject an invalid swap without changing either zone.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/zones)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-hbf-zones → [V-hbf-zones](V-hbf-zones.md)

Physical design · [hbf_blk](PNR-hbf_blk.md) · [hbf_mgt](PNR-hbf_mgt.md)

## Source and acceptance

[hbf_requirements.toml L172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L172) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.48](../../raw/hbf.pdf#page=48) · [HBF 0.7.0 p.49](../../raw/hbf.pdf#page=49) · [HBF 0.7.0 p.117](../../raw/hbf.pdf#page=117) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118)

Review the [subsystem test](SS-FTL.md) and [Passed](V-hbf-zones.md) for this requirement.

## 설계 기록 · 영역 교환과 소거 횟수

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `need/zones` → [검증 pass](V-hbf-zones.md)

## 판정할 조건

두 영역의 교환 전후 주소·소거 횟수·데이터를 대조한다. 불법 교환은 상태를 바꾸지 않으며 동시 읽기에서 다른 영역의 데이터가 나오지 않아야 한다.

## 출처

ontology/hbf_requirements.toml:172

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 43, 48, 49, 117, 118

## 구현 기준선

`full` · 교환 명령을 처리하고 동일 영역 및 범위 초과를 검사한다.

- [rtl/hbf/hbf_blk_eng.sv L1115](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1115)
- [rtl/hbf/hbf_csr.sv L376](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L376)

## 추적

[시험·증거·보류 사유](V-hbf-zones.md) → [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)

## FW 레지스터

[JOB](../fw/registers.md#job) · [JOBZ](../fw/registers.md#jobz)
