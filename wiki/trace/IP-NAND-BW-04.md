# Check the supported speed grades

**Micro Architecture Planning** · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md)

`IP-NAND-BW-04` · [Guide](../guide.md) · [Design status](../../index.html)

Verify the advertised stack height and link speed for each grade. The three peak targets are 384, 1,536 and 3,072 GB/s per stack.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-BW-04)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → IP-NAND-BW-04 → [V-NAND-BW-04](V-NAND-BW-04.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [hbf_link_dev](PNR-hbf_link_dev.md)

## Source and acceptance

[HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16)

Review the [subsystem test](SS-SUPPLY.md) and [Test planned](V-NAND-BW-04.md) for this requirement.

## 설계 기록 · 속도 등급과 스택 구성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → NAND-BW-04 → [시험 예정](V-NAND-BW-04.md)

**신규 설계 조건 · 검토 초안**

SG1·2·3의 최대 384·1,536·3,072 GB/s, x64 8·16·32 GT/s와 최대 8·16·16단의 조합을 검토한다. 512 GiB는 표 3의 구성 예시다.

## 근거와 적용 판본

[HBF p.16](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[need/grades](IP-hbf-grades.md) · [need/geometry](IP-hbf-geometry.md)

검토할 코드 · [rtl/hbf/hbf_mgt.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_mgt.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-05](IP-NAND-REF-05.md)

FW 관측점 · [BUCC](../fw/registers.md#bucc) · [BUCCAP](../fw/registers.md#buccap) · [GEO_R1](../fw/registers.md#geo_r1)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-BW-04.md) → [hbf_mgt · not_run](PNR-hbf_mgt.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md)
