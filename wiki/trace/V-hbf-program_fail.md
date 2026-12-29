# Recover from a failed page program

**Micro Architecture Planning** · [MA-WR-RESP · Write completion and recovery](../microarchitecture/MA-WR-RESP.md)

`V-hbf-program_fail` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Report the failure, isolate the affected data and verify that unrelated pages remain readable.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/program_fail)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → [IP-hbf-program_fail](IP-hbf-program_fail.md) → V-hbf-program_fail

## Source and evidence

[hbf_requirements.toml L122](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L122) · [HBF 0.7.0 p.62](../../raw/hbf.pdf#page=62) · [HBF 0.7.0 p.122](../../raw/hbf.pdf#page=122)

Integration test · [Host writes](SS-WRITE.md)

### Physical targets

[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed<br>[hbf_blk](PNR-hbf_blk.md) · Block accepted

## 설계 기록 · 프로그램 실패 후 복구

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → [need/program_fail](IP-hbf-program_fail.md) → V-hbf-program_fail

**검증 기준선 · pass**

모든 등록 문장에 유효한 시험이 있습니다.

프로그램 실패를 강제하여 페이지 0부터의 재기록, 명령별 오류 0x7 및 후속 페이지 0x6 정보 2 및 예비 블록 소진 처리를 비교한다. 성공으로 오보고한 페이지가 없어야 한다.

[별도 HBF RTL 검토](../lab.md) · tested

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/program_fail_5202 | test/tb/hbf_blk/test_hbf_blk.py::bad_blocks_with_data | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/program_fail |
| clause/program_fail_2502 | test/tb/hbf_blk/test_hbf_blk.py::first_steps | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/program_fail |
| clause/program_fail_2519 | test/tb/hbf_blk/test_hbf_blk.py::spare_blocks | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/program_fail |
| clause/program_fail_2529 | test/tb/hbf_blk/test_hbf_blk.py::spare_blocks | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/program_fail |
| clause/program_fail_2531 | test/tb/hbf_blk/test_hbf_blk.py::spare_blocks | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/program_fail |
| clause/program_fail_5177 | test/tb/hbf_wr/test_hbf_wr.py::erase_fails | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/program_fail |
| clause/program_fail_2498 | test/tb/hbf_wr/test_hbf_wr.py::program_fails | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/program_fail |
| clause/program_fail_2509 | test/tb/hbf_wr/test_hbf_wr.py::program_fails | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/program_fail |

### 기록된 실행 명령

```sh
SEED=1-3 python tb/hbf_blk/run.py blk PL_LG=4
SEED=1 python tb/hbf_wr/run.py write
```

## 관련 배치·배선

[hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_blk · accepted](PNR-hbf_blk.md)
