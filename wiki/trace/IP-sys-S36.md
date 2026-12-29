# Keep every workload moving under mixed traffic

**Micro Architecture Planning** · [MA-MEM · Memory mesh arbitration](../microarchitecture/MA-MEM.md)

`IP-sys-S36` · [Guide](../guide.md) · [Design status](../../index.html)

Run competing workloads for an extended period and measure service latency and starvation.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S36)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → IP-sys-S36 → [V-sys-S36](V-sys-S36.md)

Physical design · [system](PNR-system.md)

## Source and acceptance

[soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265) · [soc.md L270](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L270)

Review the [subsystem test](SS-QUAL.md) and [Needs evidence](V-sys-S36.md) for this requirement.

## 설계 기록 · 혼합 부하 QoS와 장시간 진행

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → `sys/S36` → [검증 gap](V-sys-S36.md)

## 판정할 조건

정상 부하에서 CPU·DMA·계산 트래픽이 모두 승인된 꼬리 지연과 처리량 한계를 지키고 과부하에서도 영구 기아가 없어야 한다.

## 출처

docs/design/soc.md:265 · docs/design/soc.md:270

## 구현 기준선

`partial` · 시스템 서비스 기준과 과부하 시험의 관찰 구간 합의가 필요하다.

- [rtl/soc/mem_node.sv L149](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_node.sv#L149)
- [rtl/soc/mesh_router.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mesh_router.sv#L160)

## 추적

[시험·증거·보류 사유](V-sys-S36.md) → [system · 별도 판정](PNR-system.md)
