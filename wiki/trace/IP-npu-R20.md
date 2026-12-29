# Stay inside the die area and routing budgets

**Micro Architecture Planning** · [MA-AREA · Floorplan envelopes](../microarchitecture/MA-AREA.md)

`IP-npu-R20` · [Guide](../guide.md) · [Design status](../../index.html)

On each 33 × 26 mm die, allow up to 60 mm² for added cells and RAM. Check each route against the 60% track-use limit.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R20)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → IP-npu-R20 → [V-npu-R20](V-npu-R20.md)

Physical design · [package](PNR-package.md)

## Source and acceptance

[soc.md L37](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L37)

Review the [subsystem test](SS-NOC.md) and [Needs evidence](V-npu-R20.md) for this requirement.

## 설계 기록 · 다이 면적과 배선 사용률

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → `npu/R20` → [검증 gap](V-npu-R20.md)

## 판정할 조건

33 × 26 mm의 각 다이에서 추가 셀과 RAM ≤60 mm², 모든 채널과 타일 상부의 경로별 트랙 사용률 ≤60%를 최종 도면과 대조한다.

## 출처

docs/design/soc.md:37

## 구현 기준선

`partial` · 다이 형상 계산은 있으나 완성 다이의 배치·배선 자료는 없다.

- [docs/design/soc.md L296](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/soc.md#L296)
- [studies/soc_arch/geo5.py L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/studies/soc_arch/geo5.py#L1)

## 추적

[시험·증거·보류 사유](V-npu-R20.md) → [package · 별도 판정](PNR-package.md)
