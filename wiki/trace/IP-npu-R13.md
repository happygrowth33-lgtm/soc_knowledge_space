# Deliver activations and partial sums on time

**Micro Architecture Planning** · [MA-BRIDGE · Compute die bridge](../microarchitecture/MA-BRIDGE.md)

`IP-npu-R13` · [Guide](../guide.md) · [Design status](../../index.html)

Check one 64 B packet per line per cycle, 128 activations per engine per cycle and 28 GB/s per stack to both dies.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R13)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → IP-npu-R13 → [V-npu-R13](V-npu-R13.md)

Physical design · [system](PNR-system.md)

## Source and acceptance

[soc.md L31](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L31)

Review the [subsystem test](SS-NOC.md) and [Needs evidence](V-npu-R13.md) for this requirement.

## 설계 기록 · 두 번째 평면의 활성값과 합계 전송

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → `npu/R13` → [검증 gap](V-npu-R13.md)

## 판정할 조건

각 라인당 64 B 패킷 1개/사이클, 엔진당 활성값 128개/사이클, 각 스택에서 두 다이로 동시 28 GB/s, 요청당 필드 2개 이상을 확인한다.

## 출처

docs/design/soc.md:31

## 구현 기준선

`full` · 소형 패킷 라우터와 활성값 수신 및 합계 반환 경로가 있다.

- [rtl/soc/eng_adapter.sv L121](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter.sv#L121)
- [rtl/soc/eng_adapter_sum.sv L55](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter_sum.sv#L55)
- [rtl/soc/mesh_router.sv L178](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mesh_router.sv#L178)

## 추적

[시험·증거·보류 사유](V-npu-R13.md) → [system · 별도 판정](PNR-system.md)
