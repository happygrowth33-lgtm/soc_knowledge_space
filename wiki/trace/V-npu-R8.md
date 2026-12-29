# Keep the flash busy across context lengths

**Micro Architecture Planning** · [MA-MODEL-PERF · Whole-step performance model](../microarchitecture/MA-MODEL-PERF.md)

`V-npu-R8` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

For M4, check at least 92% utilization at 8K, 32K and 114K and 89% at 294K. For V4.1-Flash, check 73% at 8K and 69% at 114K.

**Baseline · Model only** · [Open in the dashboard](../../index.html#req/npu/R8)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → [IP-npu-R8](IP-npu-R8.md) → V-npu-R8

## Source and evidence

[soc.md L28](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L28)

Integration test · [Expert and attention engines](SS-EXEC.md)

### Physical targets

[model](PNR-model.md) · Separate scope

## 설계 기록 · 모델과 문맥 길이별 플래시 활용률

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → [npu/R8](IP-npu-R8.md) → V-npu-R8

**검증 기준선 · pass (모델)**

체인 모델의 6개 측정점 모두 하한 충족 · 전체 칩 성능 미판정

체인 모델의 M4 이용률은 8K·32K·114K에서 각각 ≥0.92, 294K에서 ≥0.89다. V4.1-Flash는 8K ≥0.73, 114K ≥0.69다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| SOC.L28~4 | deepseek-v4.1-flash · 114400 | pass · 0.7008 / 0.69 | [chain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/chain.json) | npu/R8 |
| SOC.L28~3 | deepseek-v4.1-flash · 8000 | pass · 0.7492 / 0.73 | [chain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/chain.json) | npu/R8 |
| SOC.L28 | minimax-m4 · 114400 | pass · 0.9375 / 0.92 | [chain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/chain.json) | npu/R8 |
| SOC.L28~2 | minimax-m4 · 294000 | pass · 0.914 / 0.89 | [chain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/chain.json) | npu/R8 |
| SOC.L28 | minimax-m4 · 32000 | pass · 0.9387 / 0.92 | [chain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/chain.json) | npu/R8 |
| SOC.L28 | minimax-m4 · 8000 | pass · 0.9397 / 0.92 | [chain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/chain.json) | npu/R8 |

### 기록된 실행 명령

```sh
python ontology/mapping/mapwork/ac/replay.py chain /tmp/ac-runs
```

## 관련 배치·배선

[model · 별도 판정](PNR-model.md)
