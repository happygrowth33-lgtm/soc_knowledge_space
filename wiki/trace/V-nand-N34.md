# Limit the impact of a failed program operation

**Micro Architecture Planning** · [MA-WR-RESP · Write completion and recovery](../microarchitecture/MA-WR-RESP.md)

`V-nand-N34` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Identify every page affected by a failed program. Check that unrelated data stays readable.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N34)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [IP-nand-N34](IP-nand-N34.md) → V-nand-N34

## Source and evidence

[hbf_die.md L50](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L50) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Integration test · [Block management](SS-FTL.md)

### Physical targets

[hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed

## 설계 기록 · 프로그램 실패의 오류 범위

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [nand/N34](IP-nand-N34.md) → V-nand-N34

**검증 기준선 · pass**

지정한 세부 조건 충족 · 불량·수명·보존

프로그램 실패를 주입한 뒤 응답과 전후 페이지 및 별도 블록을 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/program_fail_5202 | test/tb/hbf_blk/test_hbf_blk.py::bad_blocks_with_data | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/program_fail |
| clause/program_fail_2502 | test/tb/hbf_blk/test_hbf_blk.py::first_steps | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/program_fail |
| clause/program_fail_5177 | test/tb/hbf_wr/test_hbf_wr.py::erase_fails | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/program_fail |
| clause/program_fail_2498 | test/tb/hbf_wr/test_hbf_wr.py::program_fails | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/program_fail |

### 기록된 실행 명령

```sh
SEED=1-3 python tb/hbf_blk/run.py blk PL_LG=4
SEED=1 python tb/hbf_wr/run.py write
```

## 관련 배치·배선

[hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)
