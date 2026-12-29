# Return reads in order for each ID

**Micro Architecture Planning** · [MA-ID · Transaction identity](../microarchitecture/MA-ID.md) · [MA-READ-AXI · AXI read ingress](../microarchitecture/MA-READ-AXI.md)

`V-hbf-read_order` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Keep the original order for requests that share an ID. Independent IDs may finish in a different order.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/read_order)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → [IP-hbf-read_order](IP-hbf-read_order.md) → V-hbf-read_order

## Source and evidence

[hbf_requirements.toml L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L78) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.57](../../raw/hbf.pdf#page=57) · [HBF 0.7.0 p.115](../../raw/hbf.pdf#page=115)

Integration test · [Host reads](SS-READ.md)

### Physical targets

[hbf_rd_port](PNR-hbf_rd_port.md) · Block accepted

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · Verilator | Run 30 read-path tests with the RTL BCH decoder on 128 planes for each of seeds 5–8. | 120/120 tests |
| [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · Verilator | Run 30 read-path tests on 128 planes with the RTL BCH decoder for each of four seeds. | 120/120 tests |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Cancellation and retry](../../runs/2026-12-30-cloud/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 동일 ID의 읽기 응답 순서

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → [need/read_order](IP-hbf-read_order.md) → V-hbf-read_order

**검증 기준선 · gap**

일부 경로만 확인 · 동일 ID 충돌을 처리하지만 다른 ID의 선행 미스가 캐시 적중을 지연시키는 편차가 있다.

동일 ID는 수락 순서와 버스트 순서를 보존한다. 독립 ID의 적중은 순서 위반이 없는 경우 선행 미스가 있어도 즉시 서비스한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/read_order_2214 | test/tb/hbf/test_hbf_read.py::cache_rules | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2214 | test/tb/hbf/test_hbf_read.py::cache_rules | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2217 | test/tb/hbf/test_hbf_read.py::cache_rules | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2217 | test/tb/hbf/test_hbf_read.py::cache_rules | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2219_2 | test/tb/hbf/test_hbf_read.py::cache_rules | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2219_2 | test/tb/hbf/test_hbf_read.py::cache_rules | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2221 | test/tb/hbf/test_hbf_read.py::cache_rules | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2221 | test/tb/hbf/test_hbf_read.py::cache_rules | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2224 | test/tb/hbf/test_hbf_read.py::cache_rules | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2224 | test/tb/hbf/test_hbf_read.py::cache_rules | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2214_2 | test/tb/hbf/test_hbf_read.py::id_comes_back | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2214_2 | test/tb/hbf/test_hbf_read.py::id_comes_back | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2214 | test/tb/hbf/test_hbf_read.py::independent | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2214 | test/tb/hbf/test_hbf_read.py::independent | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_612 | test/tb/hbf/test_hbf_read.py::independent | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_612 | test/tb/hbf/test_hbf_read.py::independent | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2214_2 | test/tb/hbf/test_hbf_read.py::same_id | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2214_2 | test/tb/hbf/test_hbf_read.py::same_id | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2219 | test/tb/hbf/test_hbf_read.py::turns | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2219 | test/tb/hbf/test_hbf_read.py::turns | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2219_2 | test/tb/hbf/test_hbf_read.py::turns | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_2219_2 | test/tb/hbf/test_hbf_read.py::turns | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_order |
| clause/read_order_612 | test/tb/hbf_csr/test_route.py::nobody_takes_the_answers | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/read_order |
| clause/read_order_1461 | test/tb/hbf_csr/test_route.py::slow_flash_and_equal_ids | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/read_order |

### 기록된 실행 명령

```sh
DEC=sw python tb/hbf/run.py read PL_LG=4
python tb/hbf/run.py read PL_LG=7
python tb/hbf_csr/run.py route PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_rd_port · accepted](PNR-hbf_rd_port.md)
