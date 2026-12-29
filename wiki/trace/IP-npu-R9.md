# Share memory bandwidth across tiles

**Micro Architecture Planning** · [MA-MEM · Memory mesh arbitration](../microarchitecture/MA-MEM.md)

`IP-npu-R9` · [Guide](../guide.md) · [Design status](../../index.html)

Measure all 32 tiles with and without ring traffic. Check 64 B per cycle and 95% utilization with no ring load.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R9)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → IP-npu-R9 → [V-npu-R9](V-npu-R9.md)

Physical design · [system](PNR-system.md)

## Source and acceptance

[soc.md L29](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L29)

Review the [subsystem test](SS-NOC.md) and [Needs evidence](V-npu-R9.md) for this requirement.

## 설계 기록 · 메모리 평면의 동시 처리량

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → `npu/R9` → [검증 gap](V-npu-R9.md)

## 판정할 조건

반 다이 32타일에서 링 부하 없이 동시 64 B/사이클 및 이용률 ≥95%를 확인한다. 링 최대·k_share 0에서 ≥40 GB/s, 목록 8개·32블록 선행 시 이용률 ≥93%다.

## 출처

docs/design/soc.md:29

## 구현 기준선

`full` · 메모리 패킷 중재, 그룹 병합과 포트 전달이 구현돼 있다.

- [rtl/soc/mem_node.sv L149](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_node.sv#L149)
- [rtl/soc/mem_port.sv L107](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_port.sv#L107)
- [rtl/soc/mesh_router.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mesh_router.sv#L160)

## 추적

[시험·증거·보류 사유](V-npu-R9.md) → [system · 별도 판정](PNR-system.md)
