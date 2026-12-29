# Write the pages of a block in sequence

**Micro Architecture Planning** · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`V-hbf-write_order` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Start at page zero. Report 0x2 for a page already written and 0x6 for a skipped page, with the correct detail code.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/write_order)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → [IP-hbf-write_order](IP-hbf-write_order.md) → V-hbf-write_order

## Source and evidence

[hbf_requirements.toml L116](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L116) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61) · [HBF 0.7.0 p.115](../../raw/hbf.pdf#page=115) · [HBF 0.7.0 p.121](../../raw/hbf.pdf#page=121) · [HBF 0.7.0 p.122](../../raw/hbf.pdf#page=122)

Integration test · [Host writes](SS-WRITE.md)

### Physical targets

[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed<br>[hbf_blk](PNR-hbf_blk.md) · Block accepted

## 설계 기록 · 블록 내 페이지 쓰기 순서

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → [need/write_order](IP-hbf-write_order.md) → V-hbf-write_order

**검증 기준선 · gap**

일부 경로만 확인 · 페이지 0과 지우기 처리는 있으나 거부된 첫 페이지 뒤의 오류 정보에 편차가 있다.

블록 내부의 4 KiB 페이지를 순서대로 쓴다. 중복·건너뛰기·거부된 페이지 0 이후 요청은 지정 오류 정보까지 일치해야 한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/write_order_2477 | test/tb/hbf_blk/test_hbf_blk.py::first_steps | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/write_order |
| clause/write_order_5177 | test/tb/hbf_wr/test_hbf_wr.py::at_once | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_order |
| clause/write_order_2285 | test/tb/hbf_wr/test_hbf_wr.py::chain | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_order |
| clause/write_order_2285_2 | test/tb/hbf_wr/test_hbf_wr.py::chain | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_order |
| clause/write_order_5178 | test/tb/hbf_wr/test_hbf_wr.py::chain | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_order |
| clause/write_order_2285_2 | test/tb/hbf_wr/test_hbf_wr.py::last_page | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_order |
| clause/write_order_2274 | test/tb/hbf_wr/test_hbf_wr.py::rounds | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_order |
| clause/write_order_5181 | test/tb/hbf_wr/test_hbf_wr.py::skipped | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_order |
| clause/write_order_5177 | test/tb/hbf_wr/test_hbf_wr.py::storm_plain | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_order |
| clause/write_order_2442 | test/tb/hbf_wr/test_hbf_wr.py::twice | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_order |
| clause/write_order_2445 | test/tb/hbf_wr/test_hbf_wr.py::twice | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_order |
| clause/write_order_5145 | test/tb/hbf_wr/test_hbf_wr.py::twice | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_order |

### 기록된 실행 명령

```sh
SEED=1-3 python tb/hbf_blk/run.py blk PL_LG=4
SEED=1 python tb/hbf_wr/run.py write
```

## 관련 배치·배선

[hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_blk · accepted](PNR-hbf_blk.md)
