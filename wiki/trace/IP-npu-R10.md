# Keep the slowest block reads within budget

**Micro Architecture Planning** · [MA-MEM · Memory mesh arbitration](../microarchitecture/MA-MEM.md)

`IP-npu-R10` · [Guide](../guide.md) · [Design status](../../index.html)

For a 4 KiB return, the 99th percentile may take up to 600 cycles for attention, 400 for matrix work and 1,800 at peak ring contention.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R10)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → IP-npu-R10 → [V-npu-R10](V-npu-R10.md)

Physical design · [system](PNR-system.md)

## Source and acceptance

[soc.md L29](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L29)

Review the [subsystem test](SS-NOC.md) and [Needs evidence](V-npu-R10.md) for this requirement.

## 설계 기록 · 블록 반환 지연의 99백분위수

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → `npu/R10` → [검증 gap](V-npu-R10.md)

## 판정할 조건

4 KiB 반환 지연의 99백분위수는 어텐션 ≤600, 행렬 ≤400, 최대 링 경합 ≤1800사이클이다.

## 출처

docs/design/soc.md:29

## 구현 기준선

`full` · 요청 큐와 블록 반환 버퍼를 구현했다. 지연 분포는 하드웨어 부하별로 측정해야 한다.

- [rtl/soc/mem_end.sv L75](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L75)
- [rtl/soc/mem_node.sv L134](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_node.sv#L134)
- [rtl/soc/mem_port.sv L111](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_port.sv#L111)

## 추적

[시험·증거·보류 사유](V-npu-R10.md) → [system · 별도 판정](PNR-system.md)
