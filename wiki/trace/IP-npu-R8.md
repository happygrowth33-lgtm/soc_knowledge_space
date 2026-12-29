# Keep the flash busy across context lengths

**Micro Architecture Planning** · [MA-MODEL-PERF · Whole-step performance model](../microarchitecture/MA-MODEL-PERF.md)

`IP-npu-R8` · [Guide](../guide.md) · [Design status](../../index.html)

For M4, check at least 92% utilization at 8K, 32K and 114K and 89% at 294K. For V4.1-Flash, check 73% at 8K and 69% at 114K.

**Baseline · Model only** · [Open in the dashboard](../../index.html#req/npu/R8)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → IP-npu-R8 → [V-npu-R8](V-npu-R8.md)

Physical design · [model](PNR-model.md)

## Source and acceptance

[soc.md L28](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L28)

Review the [subsystem test](SS-EXEC.md) and [Model only](V-npu-R8.md) for this requirement.

## 설계 기록 · 모델과 문맥 길이별 플래시 활용률

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → `npu/R8` → [검증 pass (모델)](V-npu-R8.md)

## 판정할 조건

체인 모델의 M4 이용률은 8K·32K·114K에서 각각 ≥0.92, 294K에서 ≥0.89다. V4.1-Flash는 8K ≥0.73, 114K ≥0.69다.

## 출처

docs/design/soc.md:28

## 관련 설계 노트

- [SG3 목표와 NAND 병렬성 계산](../bandwidth.md) · HBF p. 16

## 구현 기준선

`model` · 설계서가 지정한 체인 모델이다. 저장된 엔진 벤치의 링크 속도를 사용한다. 측정에 대체 블록이 포함되며 전체 RTL 속도는 아니다.

- [results/engine_speed.json L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/results/engine_speed.json#L1)
- [studies/soc_arch/play.py L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/studies/soc_arch/play.py#L21)
- [studies/soc_arch/runs_final.py L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/studies/soc_arch/runs_final.py#L30)

## 추적

[시험·증거·보류 사유](V-npu-R8.md) → [model · 별도 판정](PNR-model.md)
