# Replace bad blocks and report any loss of capacity

`IP-hbf-bad_blocks` · [Guide](../guide.md) · [Design status](../../index.html)

Handle factory defects and failures during use. Assign each spare once and report retired addresses when spares run out.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/bad_blocks)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-hbf-bad_blocks → [V-hbf-bad_blocks](V-hbf-bad_blocks.md)

Physical design · [hbf_blk](PNR-hbf_blk.md) · [hbf_mgt](PNR-hbf_mgt.md)

## 설계 기록 · 불량 블록 교체와 퇴역

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `need/bad_blocks` → [검증 gap](V-hbf-bad_blocks.md)

## 판정할 조건

공장 불량 및 동작 중 고장을 주입한다. 대체 블록의 중복 할당이 없고 예비 블록 소진 시 퇴역 주소와 용량이 맞아야 한다.

## 출처

ontology/hbf_requirements.toml:154

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 61, 121, 123

## 구현 기준선

`full` · 예비 블록, 퇴역 비트맵과 잔여 수를 관리한다.

- [rtl/hbf/hbf_blk_eng.sv L153](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L153)
- [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172)
- [rtl/hbf/hbf_blk_eng.sv L1223](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1223)

## 추적

[시험·증거·보류 사유](V-hbf-bad_blocks.md) → [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)

## FW 레지스터

[REDCAP](../fw/registers.md#redcap) · [BLOCKS](../fw/registers.md#blocks) · [SPARE](../fw/registers.md#spare)
