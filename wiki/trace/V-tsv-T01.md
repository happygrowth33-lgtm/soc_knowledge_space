# Preserve bit order through the stack

**Micro Architecture Planning** · [MA-CORE · NAND geometry adapter](../microarchitecture/MA-CORE.md) · [MA-READ-SENSE · Sense and transfer overlap](../microarchitecture/MA-READ-SENSE.md) · [MA-TSV-DATA · Vertical data path](../microarchitecture/MA-TSV-DATA.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`V-tsv-T01` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Send known patterns in both directions and compare every bit at the receiving die.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/tsv/T01)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [IP-tsv-T01](IP-tsv-T01.md) → V-tsv-T01

## Source and evidence

[hbf_die.md L75](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L75) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18)

Integration test · [Vertical connections](SS-TSV.md)

### Physical targets

[hbf_die_pins](PNR-hbf_die_pins.md) · Block accepted<br>[hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[package](PNR-package.md) · Separate scope

## 설계 기록 · 양방향 데이터와 비트 순서

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [tsv/T01](IP-tsv-T01.md) → V-tsv-T01

**검증 기준선 · pass**

지정한 세부 조건 충족 · 수직 연결 전단 RTL

각 비트를 1과 0으로 순회시키고 독립 오프셋으로 두 방향을 동시에 구동해 4단 지연 후 전수 비교한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| vertical.walking | walking | pass | [vertical](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | tsv/T01 |

### 기록된 실행 명령

```sh
python ontology/mapping/mapwork/ac/qualification/vertical.py <export>
```

## 관련 배치·배선

[hbf_die_pins · accepted](PNR-hbf_die_pins.md) / [hbf_cmd · accepted](PNR-hbf_cmd.md) / [package · 별도 판정](PNR-package.md)
