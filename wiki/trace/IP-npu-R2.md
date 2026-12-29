# Move HBM weights around the ring

**Micro Architecture Planning** · [MA-MEM · Memory mesh arbitration](../microarchitecture/MA-MEM.md) · [MA-WEIGHT · Expert weight delivery](../microarchitecture/MA-WEIGHT.md)

`IP-npu-R2` · [Guide](../guide.md) · [Design status](../../index.html)

Measure both directions together and verify readback. The controller configuration needs at least 110 GB/s in each direction.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R2)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → IP-npu-R2 → [V-npu-R2](V-npu-R2.md)

Physical design · [hbm_ctrl_ram](PNR-hbm_ctrl_ram.md) · [system](PNR-system.md)

## Source and acceptance

[soc.md L22](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L22)

Review the [subsystem test](SS-NOC.md) and [Needs evidence](V-npu-R2.md) for this requirement.

## 설계 기록 · HBM에 둔 가중치 링

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → `npu/R2` → [검증 gap](V-npu-R2.md)

## 판정할 조건

모든 링 동시 부하에서 21단 단순 메모리의 상·하향 ≥193.3·192 GB/s, 컨트롤러 연결 시 양방향 각각 ≥110 GB/s와 쓰기 뒤 읽기 일치를 확인한다.

## 출처

docs/design/soc.md:22

## 구현 기준선

`full` · 링의 워드 변환, HBM 쪽 우선 중재와 컨트롤러가 구현돼 있다.

- [rtl/hbm/hbm_ctrl.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbm/hbm_ctrl.sv#L1)
- [rtl/soc/mem_end.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L97)
- [rtl/soc/ring_link.sv L53](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ring_link.sv#L53)

## 추적

[시험·증거·보류 사유](V-npu-R2.md) → [hbm_ctrl_ram · clock tree](PNR-hbm_ctrl_ram.md) / [system · 별도 판정](PNR-system.md)
