# Keep both NAND models consistent at the pins

**Micro Architecture Planning** · [MA-CORE · NAND geometry adapter](../microarchitecture/MA-CORE.md)

`V-nand-N27` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Replay the same commands against the two models and compare the pin timing and responses.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N27)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [IP-nand-N27](IP-nand-N27.md) → V-nand-N27

## Source and evidence

[hbf_read.md L54](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L54)

Integration test · [NAND device model](SS-MEDIA.md)

### Physical targets

[media](PNR-media.md) · Separate scope

## 설계 기록 · 레거시·전체 코어 모델 핀 호환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [nand/N27](IP-nand-N27.md) → V-nand-N27

**검증 기준선 · gap**

기존 모델과 전체 모델의 공통 동작만 비교했다.

두 모델의 공통 모드 핀 파형과 각 리비전 공급사 골든 벡터를 사이클별로 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| pair.same_pins | same_pins | pass | [pair](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N27 |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_boot/run.py pair PL_LG=6
```

## 관련 배치·배선

[media · 별도 판정](PNR-media.md)
