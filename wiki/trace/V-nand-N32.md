# Measure how wear and heat affect cell errors

**Micro Architecture Planning** · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md)

`V-nand-N32` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Collect raw error distributions across temperature, retention time and erase cycles using real media.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N32)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → [IP-nand-N32](IP-nand-N32.md) → V-nand-N32

## Source and evidence

[hbf_read.md L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L66) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Integration test · [Error correction and retry](SS-ECC.md)

### Physical targets

[media](PNR-media.md) · Separate scope

## 설계 기록 · 수명·온도별 원시 셀 오류 분포

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → [nand/N32](IP-nand-N32.md) → V-nand-N32

**검증 기준선 · gap**

현재 시험은 오류 생성 모델의 동작을 확인한다. 보정용 실측 데이터가 필요하다.

로트별 원시 오류 히스토그램과 상관 오류를 측정하고 모델과 비교한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| nand.moved_levels | moved_levels | pass | [nand](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N32 |
| nand.raw_errors | raw_errors | pass | [nand](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N32 |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_boot/run.py nand PL_LG=6
```

## 관련 배치·배선

[media · 별도 판정](PNR-media.md)
