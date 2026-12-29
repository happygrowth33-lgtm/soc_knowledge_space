# How many planes can feed one channel?

**Micro Architecture Planning** · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md)

`IP-NAND-BW-01` · [Guide](../guide.md) · [Design status](../../index.html)

For 192 GB/s with 4 KiB pages, a 2 µs read needs at least 94 independent planes. At 3 µs it needs 141. A channel with 128 planes falls short in the second case.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-BW-01)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → IP-NAND-BW-01 → [V-NAND-BW-01](V-NAND-BW-01.md)

Physical design · [model](PNR-model.md) · [hbf_rd_core](PNR-hbf_rd_core.md)

## Source and acceptance

[HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Review the [subsystem test](SS-SUPPLY.md) and [Test planned](V-NAND-BW-01.md) for this requirement.

## 설계 기록 · 플레인 공급량 하한

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → NAND-BW-01 → [시험 예정](V-NAND-BW-01.md)

**신규 설계 조건 · 검토 초안**

4,096 B 단위에서 채널당 192 GB/s에 필요한 독립 플레인 수를 올림 계산한다. 128개면 이상적 tR 상한은 약 2.731 µs다.

## 근거와 적용 판본

[HBF p.16](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · [프로젝트의 SG3 공급량 모델](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

## 기존 설계와의 관계

[need/rate](IP-hbf-rate.md) · [nand/N20](IP-nand-N20.md)

검토할 코드 · [rtl/hbf/hbf_rd_core.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_rd_core.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-04](IP-NAND-REF-04.md) · [NAND-REF-05](IP-NAND-REF-05.md)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-BW-01.md) → [model · not_applicable](PNR-model.md) / [hbf_rd_core · not_run](PNR-hbf_rd_core.md)
