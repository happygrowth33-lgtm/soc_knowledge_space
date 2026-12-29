# Reset one path without disturbing another

**Micro Architecture Planning** · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md) · [MA-TSV-DATA · Vertical data path](../microarchitecture/MA-TSV-DATA.md)

`V-tsv-T03` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Reset each interface independently and verify that unrelated planes keep their state.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/tsv/T03)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [IP-tsv-T03](IP-tsv-T03.md) → V-tsv-T03

## Source and evidence

[hbf_die.md L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L76) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18)

Integration test · [Vertical connections](SS-TSV.md)

### Physical targets

[hbf_die_pins](PNR-hbf_die_pins.md) · Block accepted<br>[hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[package](PNR-package.md) · Separate scope

## 설계 기록 · 경로별 리셋과 플레인 상태 분리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [tsv/T03](IP-tsv-T03.md) → V-tsv-T03

**검증 기준선 · pass**

지정한 세부 조건 충족 · 수직 연결 전단 RTL

두 경로의 동시 트래픽 중 경로 0을 6사이클 리셋하고 복귀 후 다시 양쪽 큐를 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| vertical.reset | reset | pass | [vertical](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | tsv/T03 |

### 기록된 실행 명령

```sh
python ontology/mapping/mapwork/ac/qualification/vertical.py <export>
```

## 관련 배치·배선

[hbf_die_pins · accepted](PNR-hbf_die_pins.md) / [hbf_cmd · accepted](PNR-hbf_cmd.md) / [package · 별도 판정](PNR-package.md)
