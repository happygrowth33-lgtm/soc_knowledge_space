# Replace a failed block and handle the last spare

**Micro Architecture Planning** · [MA-BLOCK · Bad-block retirement](../microarchitecture/MA-BLOCK.md) · [MA-WR-RESP · Write completion and recovery](../microarchitecture/MA-WR-RESP.md)

`IP-nand-N35` · [Guide](../guide.md) · [Design status](../../index.html)

Check each reassignment and verify the capacity report when the device runs out of replacements.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N35)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-nand-N35 → [V-nand-N35](V-nand-N35.md)

Physical design · [hbf_blk](PNR-hbf_blk.md) · [hbf_mgt](PNR-hbf_mgt.md)

## Source and acceptance

[hbf_die.md L50](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L50) · [hbf_die.md L51](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L51)

Review the [subsystem test](SS-FTL.md) and [Passed](V-nand-N35.md) for this requirement.

## 설계 기록 · 불량 블록 교체와 예비 소진

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `nand/N35` → [검증 pass](V-nand-N35.md)

## 판정할 조건

여유가 있으면 물리 블록을 대체하고 페이지 0부터 다시 쓴다. 소진 시 0x8 정보 1, 이후 접근은 0x1이다.

## 출처

docs/design/hbf_die.md:50 · docs/design/hbf_die.md:51

## 구현 기준선

`full` · NAND 블록 교체다. TSV 신호선 교체는 독립 기능이다.

- [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172)
- [rtl/hbf/hbf_blk_eng.sv L1223](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1223)

## 추적

[시험·증거·보류 사유](V-nand-N35.md) → [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)

## FW 레지스터

[REDCAP](../fw/registers.md#redcap) · [BLOCKS](../fw/registers.md#blocks) · [SPARE](../fw/registers.md#spare)

## 관련 신규 조건

[NAND-LIFE-02](IP-NAND-LIFE-02.md)
