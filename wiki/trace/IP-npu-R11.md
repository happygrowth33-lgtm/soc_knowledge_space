# Sustain simultaneous HBM reads and writes

**Micro Architecture Planning** · [MA-MEM · Memory mesh arbitration](../microarchitecture/MA-MEM.md)

`IP-npu-R11` · [Guide](../guide.md) · [Design status](../../index.html)

In one interval, reach 200 GB/s of reads and 60 GB/s of writes through the 30-stage memory model.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R11)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → IP-npu-R11 → [V-npu-R11](V-npu-R11.md)

Physical design · [system](PNR-system.md)

## Source and acceptance

[soc.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L30)

Review the [subsystem test](SS-NOC.md) and [Needs evidence](V-npu-R11.md) for this requirement.

## 설계 기록 · 포트의 읽기·쓰기 동시 처리량

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → `npu/R11` → [검증 gap](V-npu-R11.md)

## 판정할 조건

단순 HBM을 각 방향 30단으로 연결하고 같은 구간에 읽기 ≥200 GB/s와 쓰기 ≥60 GB/s를 동시 달성한다.

## 출처

docs/design/soc.md:30

## 구현 기준선

`full` · 노드 쓰기 큐와 링 중재를 분리한다.

- [rtl/soc/mem_end.sv L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L76)
- [rtl/soc/mem_end.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L97)
- [rtl/soc/mem_port.sv L107](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_port.sv#L107)

## 추적

[시험·증거·보류 사유](V-npu-R11.md) → [system · 별도 판정](PNR-system.md)
