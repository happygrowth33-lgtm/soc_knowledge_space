# Compare interfaces in the same units

**Micro Architecture Planning** · [MA-PROPOSED-ONFI · NAND device bring-up](../microarchitecture/MA-PROPOSED-ONFI.md)

`V-NAND-ONFI-03` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Keep ONFI, Toggle DDR and the HBF core bus separate. A pin transfer rate alone cannot tell us how long a cell read takes.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-ONFI-03)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → [IP-NAND-ONFI-03](IP-NAND-ONFI-03.md) → V-NAND-ONFI-03

## Source and evidence

[Micron G9](https://www.micron.com/products/storage/nand-flash/g9-nand) · [Toggle DDR](https://apac.kioxia.com/en-apac/about/news/2026/20260804-2.html) · [ONFI 6.0](https://onfi.org/files/ONFI_6_0_Final.pdf) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Integration test · [ONFI discovery](SS-ONFI.md)

### Physical targets

[model](PNR-model.md) · Not applicable<br>[missing](PNR-missing.md) · Unassigned

## 설계 기록 · 경로와 처리량 단위 분리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-07](ARD-07.md) → [SOC-07](SOC-07.md) → [SS-ONFI](SS-ONFI.md) → [NAND-ONFI-03](IP-NAND-ONFI-03.md) → V-NAND-ONFI-03

**신규 검증 · 시험 예정**

선택한 매체의 명시적 어댑터 계약이 필요하다.

## 시험과 합격 기준

세 경로의 구성 ID를 교환해 호환되지 않는 명령이 거부되는지, 폭·단위가 없는 처리량 환산이 실패하는지 확인한다.

## 기존 시험을 조사할 출발점

[nand/N27](V-nand-N27.md) · [need/nand_cmd](V-hbf-nand_cmd.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[model · not_applicable](PNR-model.md) / [missing · unallocated](PNR-missing.md)

[상태 해석](../method.md)
