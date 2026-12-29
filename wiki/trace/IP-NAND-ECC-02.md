# Compare BCH and LDPC on the same errors

**Micro Architecture Planning** · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md)

`IP-NAND-ECC-02` · [Guide](../guide.md) · [Design status](../../index.html)

Measure the remaining error rate, read overhead, area, energy and latency on identical error traces before choosing a code.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/NAND-ECC-02)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → IP-NAND-ECC-02 → [V-NAND-ECC-02](V-NAND-ECC-02.md)

Physical design · [hbf_ecc_dec](PNR-hbf_ecc_dec.md) · [missing](PNR-missing.md)

## Source and acceptance

[SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Review the [subsystem test](SS-MARGIN.md) and [If selected](V-NAND-ECC-02.md) for this requirement.

## 설계 기록 · BCH와 LDPC 선택 평가

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → NAND-ECC-02 → [조건부](V-NAND-ECC-02.md)

**신규 설계 조건 · 검토 초안**

LDPC 채택 전 코드율·추가 판독·반복 상한·면적·소비 전력과 잔여 오류율을 기존 BCH와 같은 패턴에서 비교한다.

## 근거와 적용 판본

[프로젝트의 SG3 공급량 모델](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

## 기존 설계와의 관계

[nand/N28](IP-nand-N28.md) · [nand/N32](IP-nand-N32.md) · [nand/N33](IP-nand-N33.md)

검토할 코드 · [rtl/hbf/hbf_ecc_dec.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_ecc_dec.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-02](IP-NAND-REF-02.md) · [NAND-REF-03](IP-NAND-REF-03.md) · [NAND-REF-04](IP-NAND-REF-04.md) · [NAND-REF-05](IP-NAND-REF-05.md)

FW 관측점 · [RDCFG](../fw/registers.md#rdcfg)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-ECC-02.md) → [hbf_ecc_dec · not_run](PNR-hbf_ecc_dec.md) / [missing · unallocated](PNR-missing.md)
