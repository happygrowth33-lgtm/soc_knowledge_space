# Let a batch request release waiting reads

**Micro Architecture Planning** · [MA-READ-AXI · AXI read ingress](../microarchitecture/MA-READ-AXI.md)

`V-hbf-batch` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

A batch hint should release pending reads across ports and planes without waiting for the timer. Without a hint, honor the configured delay.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/batch)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → [IP-hbf-batch](IP-hbf-batch.md) → V-hbf-batch

## Source and evidence

[hbf_requirements.toml L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L72) · [HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.56](../../raw/hbf.pdf#page=56) · [HBF 0.7.0 p.57](../../raw/hbf.pdf#page=57)

Integration test · [Host reads](SS-READ.md)

### Physical targets

[hbf_rd_core](PNR-hbf_rd_core.md) · Clock tree · review needed

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · Verilator | Run 30 read-path tests with the RTL BCH decoder on 128 planes for each of seeds 5–8. | 120/120 tests |
| [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · Verilator | Run 30 read-path tests on 128 planes with the RTL BCH decoder for each of four seeds. | 120/120 tests |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Cancellation and retry](../../runs/2026-12-30-cloud/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 같은 페이지의 읽기 묶음

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → [need/batch](IP-hbf-batch.md) → V-hbf-batch

**검증 기준선 · gap**

일부 경로만 확인 · 묶음 기동 로직이 있지만 버퍼 부족 및 선행 거부 요청에서 타이머를 기다리는 예외가 남아 있다.

묶음 힌트는 타이머를 기다리지 않고 다른 포트·플레인의 대기 중인 일반 읽기도 포함한다. 힌트가 없을 때에는 설정한 대기 창을 지킨다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/batch_1383 | test/tb/hbf/test_hbf_read.py::batch | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/batch |
| clause/batch_1383 | test/tb/hbf/test_hbf_read.py::batch | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/batch |
| clause/batch_2234 | test/tb/hbf/test_hbf_read.py::batch | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/batch |
| clause/batch_2234 | test/tb/hbf/test_hbf_read.py::batch | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/batch |
| clause/batch_2241 | test/tb/hbf/test_hbf_read.py::batch | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/batch |
| clause/batch_2241 | test/tb/hbf/test_hbf_read.py::batch | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/batch |
| clause/batch_2199 | test/tb/hbf/test_hbf_read.py::long_list | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/batch |
| clause/batch_2199 | test/tb/hbf/test_hbf_read.py::long_list | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/batch |
| clause/batch_2199 | test/tb/hbf/test_hbf_read.py::pages | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/batch |
| clause/batch_2199 | test/tb/hbf/test_hbf_read.py::pages | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/batch |
| clause/batch_2199 | test/tb/hbf/test_hbf_read.py::single_reads_outstanding | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/batch |
| clause/batch_2199 | test/tb/hbf/test_hbf_read.py::single_reads_outstanding | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/batch |

### 기록된 실행 명령

```sh
DEC=sw python tb/hbf/run.py read PL_LG=4
python tb/hbf/run.py read PL_LG=7
```

## 관련 배치·배선

[hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md)
