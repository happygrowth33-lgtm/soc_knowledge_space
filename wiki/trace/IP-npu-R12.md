# Transfer data both ways between compute dies

**Micro Architecture Planning** · [MA-BRIDGE · Compute die bridge](../microarchitecture/MA-BRIDGE.md)

`IP-npu-R12` · [Guide](../guide.md) · [Design status](../../index.html)

Measure both directions together. Each direction needs 230 GB/s for 256 B words and 180 GB/s for 64 B packets.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R12)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → IP-npu-R12 → [V-npu-R12](V-npu-R12.md)

Physical design · [system](PNR-system.md)

## Source and acceptance

[soc.md L31](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L31)

Review the [subsystem test](SS-NOC.md) and [Needs evidence](V-npu-R12.md) for this requirement.

## 설계 기록 · 다이 간 양방향 브리지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → `npu/R12` → [검증 gap](V-npu-R12.md)

## 판정할 조건

두 계산 다이가 동시에 양방향 전송할 때 방향별 256 B 워드 ≥230 GB/s와 64 B 패킷 ≥180 GB/s를 만족한다.

## 출처

docs/design/soc.md:31

## 구현 기준선

`full` · 메모리와 소형 패킷을 별도 전송 경로에 싣는다. 축소 전송과 처리량 판정은 구분한다.

- [rtl/soc/bridge.sv L94](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/bridge.sv#L94)
- [rtl/soc/bridge_memory.sv L40](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/bridge_memory.sv#L40)
- [rtl/soc/bridge_small.sv L39](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/bridge_small.sv#L39)

## 추적

[시험·증거·보류 사유](V-npu-R12.md) → [system · 별도 판정](PNR-system.md)
