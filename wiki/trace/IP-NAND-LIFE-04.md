# Give firmware a clear health report

**Micro Architecture Planning** · [MA-PROPOSED-LIFE · NAND service life policy](../microarchitecture/MA-PROPOSED-LIFE.md)

`IP-NAND-LIFE-04` · [Guide](../guide.md) · [Design status](../../index.html)

Read the geometry, selected speed and error counters after each reset. Clear only serviced interrupt bits and preserve the separate temperature history.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-LIFE-04)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → IP-NAND-LIFE-04 → [V-NAND-LIFE-04](V-NAND-LIFE-04.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [software](PNR-software.md)

## Source and acceptance

[HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Review the [subsystem test](SS-LIFE.md) and [Test planned](V-NAND-LIFE-04.md) for this requirement.

## 설계 기록 · FW 기동과 유지보수 상태

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → NAND-LIFE-04 → [시험 예정](V-NAND-LIFE-04.md)

**신규 설계 조건 · 검토 초안**

FW는 프로파일·형상·동작 등급·오류 통계를 기록한다. 미지원 모드, 재시도 소진, 열 제한 원인을 구분한다.

## 근거와 적용 판본

[HBF p.60](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · [프로젝트의 SG3 공급량 모델](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

## 기존 설계와의 관계

[need/irq](IP-hbf-irq.md) · [need/admin_log](IP-hbf-admin_log.md) · [nand/N38](IP-nand-N38.md)

검토할 코드 · [sw/ctl/flash.c](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/sw/ctl/flash.c) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-01](IP-NAND-REF-01.md) · [NAND-REF-02](IP-NAND-REF-02.md) · [NAND-REF-03](IP-NAND-REF-03.md) · [NAND-REF-04](IP-NAND-REF-04.md) · [NAND-REF-05](IP-NAND-REF-05.md)

FW 관측점 · [ISTAT](../fw/registers.md#istat) · [IMASK](../fw/registers.md#imask) · [TMON](../fw/registers.md#tmon) · [STAT](../fw/registers.md#stat) · [GEO_R1](../fw/registers.md#geo_r1)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-LIFE-04.md) → [hbf_mgt · not_run](PNR-hbf_mgt.md) / [software · not_applicable](PNR-software.md)
