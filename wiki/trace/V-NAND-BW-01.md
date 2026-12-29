# How many planes can feed one channel?

**Micro Architecture Planning** · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md)

`V-NAND-BW-01` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

For 192 GB/s with 4 KiB pages, a 2 µs read needs at least 94 independent planes. At 3 µs it needs 141. A channel with 128 planes falls short in the second case.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/NAND-BW-01)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → [IP-NAND-BW-01](IP-NAND-BW-01.md) → V-NAND-BW-01

## Source and evidence

[HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md)

Integration test · [NAND bandwidth](SS-SUPPLY.md)

### Physical targets

[model](PNR-model.md) · Not applicable<br>[hbf_rd_core](PNR-hbf_rd_core.md) · Not run (previously clock tree) · review needed

## 설계 기록 · 플레인 공급량 하한

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → [SS-SUPPLY](SS-SUPPLY.md) → [NAND-BW-01](IP-NAND-BW-01.md) → V-NAND-BW-01

**신규 검증 · 시험 예정**

산술 회귀와 실제 병렬성 입증을 분리한다.

## 시험과 합격 기준

2 µs와 3 µs의 최소 수가 각각 94와 141인지 확인한다. 128개·3 µs의 SG3 판정은 실패여야 한다.

## 기존 시험을 조사할 출발점

[need/rate](V-hbf-rate.md) · [nand/N20](V-nand-N20.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[model · not_applicable](PNR-model.md) / [hbf_rd_core · not_run](PNR-hbf_rd_core.md)

[상태 해석](../method.md)
