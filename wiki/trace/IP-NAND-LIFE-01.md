# Refresh data before wear affects reads

**Micro Architecture Planning** · [MA-PROPOSED-LIFE · NAND service life policy](../microarchitecture/MA-PROPOSED-LIFE.md)

`IP-NAND-LIFE-01` · [Guide](../guide.md) · [Design status](../../index.html)

Measure errors over temperature, erase cycles, age and repeated reads. Set a refresh point with margin for the worst supported conditions.

**Original review note** · Define the sample size, cell distributions and acceptable failure rate for each device.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/NAND-LIFE-01)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → IP-NAND-LIFE-01 → [V-NAND-LIFE-01](V-NAND-LIFE-01.md)

Physical design · [hbf_blk](PNR-hbf_blk.md) · [hbf_mgt](PNR-hbf_mgt.md) · [media](PNR-media.md)

## Source and acceptance

[SkyHigh Rev. R p.1](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R#page=1) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Review the [subsystem test](SS-LIFE.md) and [Blocked](V-NAND-LIFE-01.md) for this requirement.

## 설계 기록 · 수명과 교란에 따른 판독 한계

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → NAND-LIFE-01 → [차단](V-NAND-LIFE-01.md)

**신규 설계 조건 · 검토 초안**

온도·P/E·보존 시간·읽기 교란별 원시 오류 분포와 정정 후 오류를 기록하고 장치별 안전 한계보다 먼저 리프레시한다.

## 근거와 적용 판본

[SLC p.1](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R) · [프로젝트의 SG3 공급량 모델](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

## 기존 설계와의 관계

[nand/N32](IP-nand-N32.md) · [nand/N38](IP-nand-N38.md) · [nand/N39](IP-nand-N39.md) · [nand/N40](IP-nand-N40.md) · [nand/N43](IP-nand-N43.md) · [nand/N44](IP-nand-N44.md)

검토할 코드 · [rtl/hbf/hbf_blk.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_blk.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-01](IP-NAND-REF-01.md) · [NAND-REF-02](IP-NAND-REF-02.md) · [NAND-REF-03](IP-NAND-REF-03.md) · [NAND-REF-04](IP-NAND-REF-04.md) · [NAND-REF-05](IP-NAND-REF-05.md)

FW 관측점 · [RDLIM](../fw/registers.md#rdlim) · [MAXPEC](../fw/registers.md#maxpec) · [AVGPEC](../fw/registers.md#avgpec) · [PECNOW](../fw/registers.md#pecnow)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-LIFE-01.md) → [hbf_blk · not_run](PNR-hbf_blk.md) / [hbf_mgt · not_run](PNR-hbf_mgt.md) / [media · external](PNR-media.md)
