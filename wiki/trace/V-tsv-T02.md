# Keep a stalled command intact

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md) · [MA-TSV-DATA · Vertical data path](../microarchitecture/MA-TSV-DATA.md)

`V-tsv-T02` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Hold each request through a stall and verify that it reaches the selected die exactly once.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/tsv/T02)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [IP-tsv-T02](IP-tsv-T02.md) → V-tsv-T02

## Source and evidence

[hbf_die.md L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L92) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18)

Integration test · [Vertical connections](SS-TSV.md)

### Physical targets

[hbf_die_pins](PNR-hbf_die_pins.md) · Block accepted<br>[hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[package](PNR-package.md) · Separate scope

## 설계 기록 · 정체 중 명령 무손실 전달

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-TSV](SS-TSV.md) → [tsv/T02](IP-tsv-T02.md) → V-tsv-T02

**검증 기준선 · pass**

지정한 세부 조건 충족 · 수직 연결 전단 RTL

고정 시드의 독립 정체를 1,200사이클 주입하고 두 큐의 비움과 단계별 상태를 비교한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| vertical.stalls | stalls | pass | [vertical](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | tsv/T02 |

### 기록된 실행 명령

```sh
python ontology/mapping/mapwork/ac/qualification/vertical.py <export>
```

## 관련 배치·배선

[hbf_die_pins · accepted](PNR-hbf_die_pins.md) / [hbf_cmd · accepted](PNR-hbf_cmd.md) / [package · 별도 판정](PNR-package.md)
