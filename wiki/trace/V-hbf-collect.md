# Handle an incomplete page write

**Micro Architecture Planning** · [MA-WR-COLLECT · Write fragment collection](../microarchitecture/MA-WR-COLLECT.md)

`V-hbf-collect` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Program a complete page once. If the timer expires before the last fragment arrives, return 0x5 and handle later pages in the right order.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/collect)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → [IP-hbf-collect](IP-hbf-collect.md) → V-hbf-collect

## Source and evidence

[hbf_requirements.toml L104](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L104) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61) · [HBF 0.7.0 p.122](../../raw/hbf.pdf#page=122)

Integration test · [Host writes](SS-WRITE.md)

### Physical targets

[hbf_wr_dir](PNR-hbf_wr_dir.md) · Block accepted · review needed<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed

## 설계 기록 · 쓰기 조각 수집과 시간 제한

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → [need/collect](IP-hbf-collect.md) → V-hbf-collect

**검증 기준선 · pass**

모든 등록 문장에 유효한 시험이 있습니다.

4 KiB의 모든 조각을 기한 내 받으면 한 번 기록한다. 시간 초과 시 해당 페이지는 0x5, 대기 중인 후속 페이지는 0x6 정보 1을 반환하고 전체 재요청은 성공해야 한다.

[별도 HBF RTL 검토](../lab.md) · tested

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/collect_2277_2 | test/tb/hbf_csr/test_regs.py::settings_reach_their_places | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/collect |
| clause/collect_2276 | test/tb/hbf_wr/test_hbf_wr.py::late | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/collect |
| clause/collect_2277 | test/tb/hbf_wr/test_hbf_wr.py::late | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/collect |
| clause/collect_2278 | test/tb/hbf_wr/test_hbf_wr.py::late | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/collect |
| clause/collect_2477 | test/tb/hbf_wr/test_hbf_wr.py::late | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/collect |
| clause/collect_2276_2 | test/tb/hbf_wr/test_hbf_wr.py::late_long | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/collect |
| clause/collect_2270 | test/tb/hbf_wr/test_hbf_wr.py::limit | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/collect |
| clause/collect_2270 | test/tb/hbf_wr/test_hbf_wr.py::storm_plain | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/collect |
| clause/collect_2276 | test/tb/hbf_wr/test_hbf_wr.py::storm_settings | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/collect |
| clause/collect_2278 | test/tb/hbf_wr/test_hbf_wr.py::storm_settings | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/collect |
| clause/collect_5174 | test/tb/hbf_wr/test_hbf_wr.py::storm_settings | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/collect |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
SEED=1 python tb/hbf_wr/run.py write
```

## 관련 배치·배선

[hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md)
