# Run flash maintenance in the background

**Micro Architecture Planning** · [MA-HOST · Host work and maintenance](../microarchitecture/MA-HOST.md) · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`IP-npu-R21` · [Guide](../guide.md) · [Design status](../../index.html)

Measure rewrite rates at full and thermally limited speeds while keeping the expert bandwidth loss at or below 1%.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R21)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → IP-npu-R21 → [V-npu-R21](V-npu-R21.md)

Physical design · [software](PNR-software.md)

## Source and acceptance

[soc.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L38) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118)

Review the [subsystem test](SS-FW.md) and [Needs evidence](V-npu-R21.md) for this requirement.

## 설계 기록 · 백그라운드 플래시 관리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → `npu/R21` → [검증 gap](V-npu-R21.md)

## 판정할 조건

M4·V4.1의 스택당 재기록률이 최고 속도에서 각각 ≥5.7·4.6 GB/s, 열 제한에서 ≥1.2·1.0 GB/s이며 R1 성능 하락이 1% 이하여야 한다.

## 출처

docs/design/soc.md:38

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 118

## 구현 기준선

`full` · 펌웨어가 채널별 관리 작업을 순회하고 DMA로 복사·종료를 관리한다.

- [rtl/soc/chan_dma.sv L192](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/chan_dma.sv#L192)
- [sw/ctl/care.c L232](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/care.c#L232)
- [sw/ctl/care.c L247](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/care.c#L247)

## 추적

[시험·증거·보류 사유](V-npu-R21.md) → [software · 별도 판정](PNR-software.md)
