# Return each sensing result once

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md) · [MA-READ-SENSE · Sense and transfer overlap](../microarchitecture/MA-READ-SENSE.md)

`V-nand-N06` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Hold a completed result while the receiver is busy. Deliver it once when the receiver resumes.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N06)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → [IP-nand-N06](IP-nand-N06.md) → V-nand-N06

## Source and evidence

[hbf_die.md L88](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L88) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Integration test · [NAND scheduling](SS-CMD.md)

### Physical targets

[hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed

## 설계 기록 · 센스 보고 역압과 중복 방지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → [nand/N06](IP-nand-N06.md) → V-nand-N06

**검증 기준선 · pass**

지정한 세부 조건 충족 · 명령·플레인 제어

보고 포트를 멈춰 큐를 채운 뒤 재개하고 명령 수와 보고 수를 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| all.every_cycle | every_cycle | pass | [cmd](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N06 |
| all.held_back | held_back | pass | [cmd](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N06 |
| all.every_cycle | every_cycle | pass | [cmd0](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N06 |
| all.held_back | held_back | pass | [cmd0](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N06 |
| all.every_cycle | every_cycle | pass | [cmd8](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N06 |
| all.held_back | held_back | pass | [cmd8](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N06 |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_blk/run.py cmd PL_LG=4 STAGES=4
SEED=1 python tb/hbf_blk/run.py cmd PL_LG=4 STAGES=0
SEED=1 python tb/hbf_blk/run.py cmd PL_LG=4 STAGES=8
```

## 관련 배치·배선

[hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)
