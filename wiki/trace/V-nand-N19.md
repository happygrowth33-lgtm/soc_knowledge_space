# Check the physical page and block layout

**Micro Architecture Planning** · [MA-CORE · NAND geometry adapter](../microarchitecture/MA-CORE.md)

`V-nand-N19` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Match the reported page, block and plane sizes to the device and to the address decoder.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N19)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [IP-nand-N19](IP-nand-N19.md) → V-nand-N19

## Source and evidence

[hbf_read.md L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L19) · [hbf_die.md L43](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L43)

Integration test · [NAND device model](SS-MEDIA.md)

### Physical targets

[media](PNR-media.md) · Separate scope

## 설계 기록 · 페이지·블록·플레인 형상 일치

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [nand/N19](IP-nand-N19.md) → V-nand-N19

**검증 기준선 · gap**

현재 코어는 동작 모델이며 기존 패턴 시험은 축소 형상이다.

실물 형상표와 주소 디코더를 대조하고 모든 경계 앞뒤 주소에 다른 패턴을 기록해 읽는다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| nand.contents_and_code | contents_and_code | pass | [nand](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N19 |
| nand.contents_from_a_file | contents_from_a_file | pass | [nand](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N19 |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_boot/run.py nand PL_LG=6
```

## 관련 배치·배선

[media · 별도 판정](PNR-media.md)
