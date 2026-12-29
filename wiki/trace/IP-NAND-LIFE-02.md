# Preserve the map through power loss

**Micro Architecture Planning** · [MA-PROPOSED-LIFE · NAND service life policy](../microarchitecture/MA-PROPOSED-LIFE.md)

`IP-NAND-LIFE-02` · [Guide](../guide.md) · [Design status](../../index.html)

Interrupt the move before each commit point. Reboot with one complete mapping and verify that firmware receives the last-spare warning.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-LIFE-02)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → IP-NAND-LIFE-02 → [V-NAND-LIFE-02](V-NAND-LIFE-02.md)

Physical design · [hbf_boot](PNR-hbf_boot.md) · [hbf_blk](PNR-hbf_blk.md) · [hbf_wr_ctl](PNR-hbf_wr_ctl.md)

## Source and acceptance

[HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Review the [subsystem test](SS-LIFE.md) and [Test planned](V-NAND-LIFE-02.md) for this requirement.

## 설계 기록 · FTL 원자성·퇴역·예비 소진

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-LIFE](SS-LIFE.md) → NAND-LIFE-02 → [시험 예정](V-NAND-LIFE-02.md)

**신규 설계 조건 · 검토 초안**

불량 블록을 할당하지 않고 매핑 표 전환 중 전원이 끊겨도 마지막 유효 세대만 선택한다. 예비 소진은 호스트에 보고한다.

## 근거와 적용 판본

[HBF p.60](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · [프로젝트의 SG3 공급량 모델](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

## 기존 설계와의 관계

[nand/N15](IP-nand-N15.md) · [nand/N24](IP-nand-N24.md) · [nand/N35](IP-nand-N35.md) · [nand/N36](IP-nand-N36.md)

검토할 코드 · [rtl/hbf/hbf_boot.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-05](IP-NAND-REF-05.md)

FW 관측점 · [COPY](../fw/registers.md#copy) · [SPARE](../fw/registers.md#spare) · [BLOCKS](../fw/registers.md#blocks) · [ISTAT](../fw/registers.md#istat)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-LIFE-02.md) → [hbf_boot · not_run](PNR-hbf_boot.md) / [hbf_blk · not_run](PNR-hbf_blk.md) / [hbf_wr_ctl · not_run](PNR-hbf_wr_ctl.md)
