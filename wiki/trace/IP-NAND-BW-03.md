# Measure all 16 channels at once

**Micro Architecture Planning** · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md)

`IP-NAND-BW-03` · [Guide](../guide.md) · [Design status](../../index.html)

Count useful completed bytes over the same interval. Each channel must sustain 192 GB/s for a total of 3,072 GB/s. Exclude retries, headers and padding.

**Original review note** · We need a physical multichannel setup and measurements for the PHY, yield and thermal limits.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/NAND-BW-03)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → IP-NAND-BW-03 → [V-NAND-BW-03](V-NAND-BW-03.md)

Physical design · [hbf_base_die_ch](PNR-hbf_base_die_ch.md) · [hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · [system](PNR-system.md)

## Source and acceptance

[HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Review the [subsystem test](SS-SUPPLY.md) and [Blocked](V-NAND-BW-03.md) for this requirement.

## 설계 기록 · 전 채널 SG3 유효 대역폭

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → NAND-BW-03 → [차단](V-NAND-BW-03.md)

**신규 설계 조건 · 검토 초안**

동일 측정 구간에 16개 채널 각각 192 GB/s 이상, 합계 3,072 GB/s 이상이어야 한다. 헤더·패딩·재전송은 유효량에서 뺀다.

## 근거와 적용 판본

[HBF p.16](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · [프로젝트의 SG3 공급량 모델](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

## 기존 설계와의 관계

[need/rate](IP-hbf-rate.md) · [need/channels](IP-hbf-channels.md)

검토할 코드 · [rtl/hbf/hbf_rd_port.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_rd_port.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-05](IP-NAND-REF-05.md)

FW 관측점 · [BUCC](../fw/registers.md#bucc) · [BUCCAP](../fw/registers.md#buccap)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-BW-03.md) → [hbf_base_die_ch · not_run](PNR-hbf_base_die_ch.md) / [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md) / [system · external](PNR-system.md)
