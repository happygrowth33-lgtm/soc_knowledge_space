# Warn when a block exceeds its read limit

**Micro Architecture Planning** · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`V-hbf-read_count` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Count physical reads, check the warning threshold and verify how each counter changes after a refresh.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/read_count)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [IP-hbf-read_count](IP-hbf-read_count.md) → V-hbf-read_count

## Source and evidence

[hbf_requirements.toml L148](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L148) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118)

Integration test · [Block management](SS-FTL.md)

### Physical targets

[hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## 설계 기록 · 블록별 읽기 횟수와 경고

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [need/read_count](IP-hbf-read_count.md) → V-hbf-read_count

**검증 기준선 · pass**

모든 등록 문장에 유효한 시험이 있습니다.

실제 센스마다 횟수를 한 번 증가시키고 임계치를 낮춘 뒤 최대 64회 읽기 안에 초과를 보고한다. 임계치 전후의 경고와 포화·소거·재시작 처리 결과를 기준값과 비교한다.

[별도 HBF RTL 검토](../lab.md) · tested

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/read_count_5007 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_count |
| clause/read_count_5007 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_count |
| clause/read_count_702_2 | test/tb/hbf/test_hbf_read.py::mixed | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_count |
| clause/read_count_702_2 | test/tb/hbf/test_hbf_read.py::mixed | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_count |
| clause/read_count_5004 | test/tb/hbf_blk/test_hbf_blk.py::counters | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/read_count |
| clause/read_count_5007 | test/tb/hbf_blk/test_hbf_blk.py::counters | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/read_count |
| clause/read_count_702_2 | test/tb/hbf_blk/test_hbf_blk.py::counters | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/read_count |
| clause/read_count_5006_2 | test/tb/hbf_blk/test_hbf_blk.py::limit_lowered | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/read_count |
| clause/read_count_5004 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/read_count |
| clause/read_count_5004 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/read_count |
| clause/read_count_5004 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/read_count |
| clause/read_count_702 | test/tb/hbf_blk/test_hbf_blk.py::resets | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/read_count |
| clause/read_count_702 | test/tb/hbf_blk/test_hbf_blk.py::resets | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/read_count |
| clause/read_count_702 | test/tb/hbf_blk/test_hbf_blk.py::resets | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/read_count |
| clause/read_count_5006 | test/tb/hbf_csr/test_regs.py::blocks_and_zones | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/read_count |

### 기록된 실행 명령

```sh
DEC=sw python tb/hbf/run.py read PL_LG=4
python tb/hbf/run.py read PL_LG=7
SEED=1-3 python tb/hbf_blk/run.py blk PL_LG=4
SEED=11-14 CASE=random|resets|settings python tb/hbf_blk/run.py blk PL_LG=4
SEED=4-10 CASE=random|settings_at python tb/hbf_blk/run.py blk PL_LG=4
SEED=1-10 CASE=resets python tb/hbf_blk/run.py blk PL_LG=4
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)
