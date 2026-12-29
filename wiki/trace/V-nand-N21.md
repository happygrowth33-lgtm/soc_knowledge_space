# Honor program and erase timing

**Micro Architecture Planning** · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`V-nand-N21` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the busy interval, completion time and error status for each operation.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N21)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [IP-nand-N21](IP-nand-N21.md) → V-nand-N21

## Source and evidence

[hbf_read.md L55](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L55) · [hbf_read.md L58](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L58)

Integration test · [NAND device model](SS-MEDIA.md)

### Physical targets

[media](PNR-media.md) · Separate scope

## 설계 기록 · 프로그램·소거 타이밍과 상태

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [nand/N21](IP-nand-N21.md) → V-nand-N21

**검증 기준선 · gap**

공급사 코너 데이터가 없어 설정 가능한 모델로만 시험했다.

수명 초기·말기와 전압·온도 경계의 실측 분포를 구하고 최악 지연까지 상태를 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| misuse.misuse_0 | misuse_0 | pass | [misuse](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N21 |
| misuse.misuse_1 | misuse_1 | pass | [misuse](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N21 |
| nand.program_and_erase | program_and_erase | pass | [nand](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N21 |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_boot/run.py misuse PL_LG=6
SEED=1 python tb/hbf_boot/run.py nand PL_LG=6
```

## 관련 배치·배선

[media · 별도 판정](PNR-media.md)
