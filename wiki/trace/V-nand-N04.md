# Make progress on writes and erases

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md) · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md)

`V-nand-N04` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

A continuous stream of reads must still leave opportunities to program and erase blocks.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N04)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → [IP-nand-N04](IP-nand-N04.md) → V-nand-N04

## Source and evidence

[hbf_die.md L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L92) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Integration test · [NAND scheduling](SS-CMD.md)

### Physical targets

[hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed

## 설계 기록 · 쓰기·소거 기아 방지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → [nand/N04](IP-nand-N04.md) → V-nand-N04

**검증 기준선 · pass**

지정한 세부 조건 충족 · 명령·플레인 제어

연속 읽기 중 소거와 프로그램을 대기시키고 수락된 추월 명령 수와 최종 진행을 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| all.never_shut_out | never_shut_out | pass | [cmd](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N04 |
| all.reads_first | reads_first | pass | [cmd](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N04 |
| all.never_shut_out | never_shut_out | pass | [cmd0](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N04 |
| all.reads_first | reads_first | pass | [cmd0](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N04 |
| all.never_shut_out | never_shut_out | pass | [cmd8](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N04 |
| all.reads_first | reads_first | pass | [cmd8](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N04 |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_blk/run.py cmd PL_LG=4 STAGES=4
SEED=1 python tb/hbf_blk/run.py cmd PL_LG=4 STAGES=0
SEED=1 python tb/hbf_blk/run.py cmd PL_LG=4 STAGES=8
```

## 관련 배치·배선

[hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)
