# Compare interfaces in the same units

**Micro Architecture Planning** · [MA-PROPOSED-ONFI · NAND device bring-up](../microarchitecture/MA-PROPOSED-ONFI.md)

`IP-NAND-ONFI-03` · [Guide](../guide.md) · [Design status](../../index.html)

Keep ONFI, Toggle DDR and the HBF core bus separate. A pin transfer rate alone cannot tell us how long a cell read takes.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-ONFI-03)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → IP-NAND-ONFI-03 → [V-NAND-ONFI-03](V-NAND-ONFI-03.md)

Physical design · [model](PNR-model.md) · [missing](PNR-missing.md)

## Source and acceptance

[Micron G9](https://www.micron.com/products/storage/nand-flash/g9-nand) · [Toggle DDR](https://apac.kioxia.com/en-apac/about/news/2026/20260804-2.html) · [ONFI 6.0](https://onfi.org/files/ONFI_6_0_Final.pdf) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Review the [subsystem test](SS-ONFI.md) and [Test planned](V-NAND-ONFI-03.md) for this requirement.

## 설계 기록 · 경로와 처리량 단위 분리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → NAND-ONFI-03 → [시험 예정](V-NAND-ONFI-03.md)

**신규 설계 조건 · 검토 초안**

ONFI, Toggle DDR 6.0과 HBF 내부 버스의 명령·단위·지원 표를 분리한다. 공개 G9 I/O 3.6 GB/s와 QLC 4.8 Gb/s를 코어 tR로 변환하지 않는다.

## 근거와 적용 판본

[Micron G9 TLC I/O 사양](https://www.micron.com/products/storage/nand-flash/g9-nand) · [KIOXIA·Sandisk 4.8 Gb/s Toggle DDR 6.0 발표](https://apac.kioxia.com/en-apac/about/news/2026/20260804-2.html) · [ONFI 6.0 온라인 규격 · 2025-12-18](https://onfi.org/files/ONFI_6_0_Final.pdf) · [프로젝트의 SG3 공급량 모델](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

## 기존 설계와의 관계

[nand/N27](IP-nand-N27.md) · [need/nand_cmd](IP-hbf-nand_cmd.md)

검토할 코드 · [tb/hbf_boot/nand_full.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/tb/hbf_boot/nand_full.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

[매체 후보](profiles.md) · [NAND-REF-01](IP-NAND-REF-01.md) · [NAND-REF-02](IP-NAND-REF-02.md) · [NAND-REF-03](IP-NAND-REF-03.md) · [NAND-REF-04](IP-NAND-REF-04.md) · [NAND-REF-05](IP-NAND-REF-05.md)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-NAND-ONFI-03.md) → [model · not_applicable](PNR-model.md) / [missing · unallocated](PNR-missing.md)
