# Schedule flash operations without collisions

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md)

`V-hbf-nand_cmd` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compete reads, programs and erases at the busy boundary. No command may run twice or claim a plane that is already in use.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/nand_cmd)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → [IP-hbf-nand_cmd](IP-hbf-nand_cmd.md) → V-hbf-nand_cmd

## Source and evidence

[hbf_requirements.toml L142](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L142) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61)

Integration test · [NAND scheduling](SS-CMD.md)

### Physical targets

[hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed

## 설계 기록 · NAND 명령과 스케줄링

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → [need/nand_cmd](IP-hbf-nand_cmd.md) → V-hbf-nand_cmd

**검증 기준선 · gap**

입력 변경 2건

읽기·프로그램·지우기 경쟁, 최대 동시성 및 busy 경계에서 불법 명령, 이중 발행, 데이터 혼선이 없어야 한다.

[별도 HBF RTL 검토](../lab.md) · older

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/nand_cmd_698_3 | never_shut_out | pass | [cmd](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | need/nand_cmd |
| clause/nand_cmd_698_3 | reads_first | pass | [cmd](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | need/nand_cmd |
| clause/nand_cmd_694 | traffic | pass | [cmd](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | need/nand_cmd |
| clause/nand_cmd_698_3 | never_shut_out | pass | [cmd0](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | need/nand_cmd |
| clause/nand_cmd_698_3 | reads_first | pass | [cmd0](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | need/nand_cmd |
| clause/nand_cmd_694 | traffic | pass | [cmd0](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | need/nand_cmd |
| clause/nand_cmd_698_3 | never_shut_out | pass | [cmd8](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | need/nand_cmd |
| clause/nand_cmd_698_3 | reads_first | pass | [cmd8](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | need/nand_cmd |
| clause/nand_cmd_694 | traffic | pass | [cmd8](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | need/nand_cmd |
| clause/nand_cmd_699 | test/tb/hbf_wr/test_hbf_wr.py::erase_fails | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/nand_cmd |
| clause/nand_cmd_698_2 | test/tb/hbf_wr/test_hbf_wr.py::limits | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/nand_cmd |
| clause/nand_cmd_698_2 | test/tb/hbf_wr/test_hbf_wr.py::limits_moving | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/nand_cmd |
| clause/nand_cmd_699 | test/tb/hbf_wr/test_hbf_wr.py::program_fails | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/nand_cmd |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_blk/run.py cmd PL_LG=4 STAGES=4
SEED=1 python tb/hbf_blk/run.py cmd PL_LG=4 STAGES=0
SEED=1 python tb/hbf_blk/run.py cmd PL_LG=4 STAGES=8
SEED=1 python tb/hbf_wr/run.py write
```

## 관련 배치·배선

[hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)
