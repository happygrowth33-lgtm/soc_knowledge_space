# Overlap sensing and data transfer safely

**Micro Architecture Planning** · [MA-READ-SENSE · Sense and transfer overlap](../microarchitecture/MA-READ-SENSE.md)

`V-nand-N20` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the read latency and the two data latches. A new sense must leave a transfer in progress intact.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N20)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [IP-nand-N20](IP-nand-N20.md) → V-nand-N20

## Source and evidence

[hbf_read.md L54](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L54) · [hbf_read.md L56](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L56)

Integration test · [NAND device model](SS-MEDIA.md)

### Physical targets

[media](PNR-media.md) · Separate scope

## 설계 기록 · 센스 지연과 이중 래치

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [nand/N20](IP-nand-N20.md) → V-nand-N20

**검증 기준선 · gap**

모델의 래치와 설정 지연을 확인했다. 매체 실측이 필요하다.

동일·다른 워드라인과 출력 지연을 조합해 소자 코너별 센스 시각과 데이터 순서를 기록한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| misuse.misuse_5 | misuse_5 | pass | [misuse](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N20 |
| misuse.misuse_7 | misuse_7 | pass | [misuse](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N20 |
| nand.timing | timing | pass | [nand](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N20 |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_boot/run.py misuse PL_LG=6
SEED=1 python tb/hbf_boot/run.py nand PL_LG=6
```

## 관련 배치·배선

[media · 별도 판정](PNR-media.md)
