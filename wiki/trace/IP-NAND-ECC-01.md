# Make room for error correction

**Micro Architecture Planning** · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md)

`IP-NAND-ECC-01` · [Guide](../guide.md) · [Design status](../../index.html)

A 4 KiB page holds 64 codewords. Each needs eight extra bytes. Reject layouts with less than 512 spare bytes plus any required metadata.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-ECC-01)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → IP-NAND-ECC-01 → [V-NAND-ECC-01](V-NAND-ECC-01.md)

Physical design · [hbf_ecc_dec](PNR-hbf_ecc_dec.md) · [hbf_dat](PNR-hbf_dat.md) · [media](PNR-media.md)

## Source and acceptance

[SkyHigh Rev. R p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=17) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Review the [subsystem test](SS-MARGIN.md) and [Test planned](V-NAND-ECC-01.md) for this requirement.

## 설계 기록 · BCH 저장 공간 경계

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-MARGIN](SS-MARGIN.md) → NAND-ECC-01 → [시험 예정](V-NAND-ECC-01.md)

**신규 설계 조건 · 검토 초안**

현재 512→576 bit 부호를 64회 쓰면 4 KiB당 512 B가 추가된다. 메타데이터를 포함한 여유 공간 산정 후 부족한 형상은 차단한다.

## 근거와 적용 판본

[SLC p.17](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R) · [프로젝트의 SG3 공급량 모델](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

## 기존 설계와의 관계

[nand/N19](IP-nand-N19.md) · [nand/N28](IP-nand-N28.md)

검토할 코드 · [rtl/hbf_ecc/bch_enc.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf_ecc/bch_enc.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-01](IP-NAND-REF-01.md) · [NAND-REF-05](IP-NAND-REF-05.md)

FW 관측점 · [GEO_R1](../fw/registers.md#geo_r1)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-ECC-01.md) → [hbf_ecc_dec · not_run](PNR-hbf_ecc_dec.md) / [hbf_dat · not_run](PNR-hbf_dat.md) / [media · external](PNR-media.md)
