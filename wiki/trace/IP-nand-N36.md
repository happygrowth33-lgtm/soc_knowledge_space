# Warn when only one spare block remains

**Micro Architecture Planning** · [MA-BLOCK · Bad-block retirement](../microarchitecture/MA-BLOCK.md) · [MA-WR-RESP · Write completion and recovery](../microarchitecture/MA-WR-RESP.md)

`IP-nand-N36` · [Guide](../guide.md) · [Design status](../../index.html)

Drive the spare count through the threshold and check the host notification and recovery path.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N36)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → IP-nand-N36 → [V-nand-N36](V-nand-N36.md)

Physical design · [hbf_blk](PNR-hbf_blk.md) · [hbf_mgt](PNR-hbf_mgt.md)

## Source and acceptance

[hbf_die.md L50](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L50)

Review the [subsystem test](SS-FTL.md) and [Needs evidence](V-nand-N36.md) for this requirement.

## 설계 기록 · 마지막 예비 블록 경보

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → `nand/N36` → [검증 gap](V-nand-N36.md)

## 판정할 조건

각 플레인의 마지막 예비 블록 사용 시 용량 감소 전에 해당 플레인의 로그와 인터럽트가 정확히 한 번 발생한다.

## 출처

docs/design/hbf_die.md:50

## 구현 기준선

`partial` · 기존 문장은 경보의 시험 강도가 부족하다.

- [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172)
- [rtl/hbf/hbf_csr_regs.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L196)

## 추적

[시험·증거·보류 사유](V-nand-N36.md) → [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)

## FW 레지스터

[REDCAP](../fw/registers.md#redcap) · [BLOCKS](../fw/registers.md#blocks) · [SPARE](../fw/registers.md#spare)

## 관련 신규 조건

[NAND-LIFE-02](IP-NAND-LIFE-02.md)
