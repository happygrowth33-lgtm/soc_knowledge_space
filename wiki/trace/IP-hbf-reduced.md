# Remember which blocks have retired

**Micro Architecture Planning** · [MA-BLOCK · Bad-block retirement](../microarchitecture/MA-BLOCK.md)

`IP-hbf-reduced` · [Guide](../guide.md) · [Design status](../../index.html)

Check the retirement map and usable capacity before and after a restart. Reject every access to a retired address.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/reduced)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-hbf-reduced → [V-hbf-reduced](V-hbf-reduced.md)

Physical design · [hbf_blk](PNR-hbf_blk.md) · [hbf_mgt](PNR-hbf_mgt.md)

## Source and acceptance

[hbf_requirements.toml L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L160) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.50](../../raw/hbf.pdf#page=50) · [HBF 0.7.0 p.51](../../raw/hbf.pdf#page=51) · [HBF 0.7.0 p.62](../../raw/hbf.pdf#page=62) · [HBF 0.7.0 p.76](../../raw/hbf.pdf#page=76) · [HBF 0.7.0 p.120](../../raw/hbf.pdf#page=120) · [HBF 0.7.0 p.121](../../raw/hbf.pdf#page=121)

Review the [subsystem test](SS-FTL.md) and [Needs evidence](V-hbf-reduced.md) for this requirement.

## 설계 기록 · 퇴역 블록 지도 유지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `need/reduced` → [검증 gap](V-hbf-reduced.md)

## 판정할 조건

퇴역 전후 및 재기동 후 비트맵과 가용 용량을 참조 지도와 대조한다. 퇴역 주소 접근은 모두 거부한다.

## 출처

ontology/hbf_requirements.toml:160

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 43, 50, 51, 62, 120, 121

## 구현 기준선

`full` · 퇴역 비트맵을 축소 용량 명령으로 노출한다.

- [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172)
- [rtl/hbf/hbf_csr.sv L388](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L388)

## 추적

[시험·증거·보류 사유](V-hbf-reduced.md) → [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)
