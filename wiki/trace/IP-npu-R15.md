# Keep attention tiles busy between jobs

**Micro Architecture Planning** · [MA-ISSUE · Tile issue schedule](../microarchitecture/MA-ISSUE.md)

`IP-npu-R15` · [Guide](../guide.md) · [Design status](../../index.html)

A record arriving 600 cycles early must allow a seamless handoff. Delays must never cause skipped or repeated jobs.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R15)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → IP-npu-R15 → [V-npu-R15](V-npu-R15.md)

Physical design · [attn_tile](PNR-attn_tile.md) · [software](PNR-software.md)

## Source and acceptance

[soc.md L32](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L32)

Review the [subsystem test](SS-FW.md) and [Needs evidence](V-npu-R15.md) for this requirement.

## 설계 기록 · 어텐션 타일의 제어 대기 방지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → `npu/R15` → [검증 gap](V-npu-R15.md)

## 판정할 조건

타일 레코드가 600사이클 선행하면 작업 사이 제어 유휴 0사이클이며 지연 시 작업을 중복하거나 건너뛰지 않는다.

## 출처

docs/design/soc.md:32

## 구현 기준선

`partial` · 어텐션 계산 블록은 있지만 통합 데모에서 타일 작업 발행 일부는 하네스가 담당한다.

- [rtl/attn/attn_tile.sv L20](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/attn/attn_tile.sv#L20)
- [sw/ctl/play.c L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L66)
- [tb/soc/distributed/compute_slice.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/soc/distributed/compute_slice.sv#L1)

## 추적

[시험·증거·보류 사유](V-npu-R15.md) → [attn_tile · wires drawn](PNR-attn_tile.md) / [software · 별도 판정](PNR-software.md)
