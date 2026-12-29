# Keep each read inside one page

**Micro Architecture Planning** · [MA-READ-AXI · AXI read ingress](../microarchitecture/MA-READ-AXI.md)

`V-hbf-read_sizes` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Accept aligned reads from 64 bytes to 4 KiB in 64-byte steps. Reject a burst that crosses a 4 KiB page boundary.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/read_sizes)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → [IP-hbf-read_sizes](IP-hbf-read_sizes.md) → V-hbf-read_sizes

## Source and evidence

[hbf_requirements.toml L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L34) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.56](../../raw/hbf.pdf#page=56)

Integration test · [Host reads](SS-READ.md)

### Physical targets

[hbf_rd_port](PNR-hbf_rd_port.md) · Block accepted

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · Verilator | Run 30 read-path tests with the RTL BCH decoder on 128 planes for each of seeds 5–8. | 120/120 tests |
| [CLOUD-LAT](../../runs/2026-12-30-cloud/sim/lat.log) · Verilator | Measure idle read overhead at a 1 ns RTL clock, excluding modeled sense time. | 1/1 suite |
| [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · Verilator | Run 30 read-path tests on 128 planes with the RTL BCH decoder for each of four seeds. | 120/120 tests |
| [DIR-LATENCY](../../runs/2026-12-30-directory/sim/latency.log) · Verilator | At idle, a cold 4 KiB read completed in 149 ns after subtracting the modeled 2,000 ns sense time. | 1/1 suite |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Cancellation and retry](../../runs/2026-12-30-cloud/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 64 B 단위의 페이지 내 읽기

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → [need/read_sizes](IP-hbf-read_sizes.md) → V-hbf-read_sizes

**검증 기준선 · pass**

모든 등록 문장에 유효한 시험이 있습니다.

64 B 정렬, 1~64 beat, 4 KiB 페이지 내의 읽기는 비트 일치와 마지막 RLAST를 보장한다. 비정렬·경계 초과는 0x3으로 거부한다.

[별도 HBF RTL 검토](../lab.md) · older

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/read_sizes_2201 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2201 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_547_2 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_547_2 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_548 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_548 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_616 | test/tb/hbf/test_hbf_read.py::crowd | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_616 | test/tb/hbf/test_hbf_read.py::crowd | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2205 | test/tb/hbf/test_hbf_read.py::high_ids | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2205 | test/tb/hbf/test_hbf_read.py::high_ids | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2205 | test/tb/hbf/test_hbf_read.py::id_table | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2205 | test/tb/hbf/test_hbf_read.py::id_table | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_547 | test/tb/hbf/test_hbf_read.py::mixed | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_547 | test/tb/hbf/test_hbf_read.py::mixed | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2202 | test/tb/hbf/test_hbf_read.py::mixed_fast | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2202 | test/tb/hbf/test_hbf_read.py::mixed_fast | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_547 | test/tb/hbf/test_hbf_read.py::mixed_fast | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_547 | test/tb/hbf/test_hbf_read.py::mixed_fast | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_616 | test/tb/hbf/test_hbf_read.py::page_over_all_ports | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_616 | test/tb/hbf/test_hbf_read.py::page_over_all_ports | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2199 | test/tb/hbf/test_hbf_read.py::pages | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2199 | test/tb/hbf/test_hbf_read.py::pages | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2202 | test/tb/hbf/test_hbf_read.py::same_id | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2202 | test/tb/hbf/test_hbf_read.py::same_id | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2205 | test/tb/hbf/test_hbf_read.py::same_id | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2205 | test/tb/hbf/test_hbf_read.py::same_id | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_616 | test/tb/hbf/test_hbf_read.py::shared | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_616 | test/tb/hbf/test_hbf_read.py::shared | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2199 | test/tb/hbf/test_hbf_read.py::single_reads_outstanding | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2199 | test/tb/hbf/test_hbf_read.py::single_reads_outstanding | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2199_2 | test/tb/hbf/test_hbf_read.py::single_reads_outstanding | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2199_2 | test/tb/hbf/test_hbf_read.py::single_reads_outstanding | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2205 | test/tb/hbf/test_hbf_read.py::single_reads_outstanding | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |
| clause/read_sizes_2205 | test/tb/hbf/test_hbf_read.py::single_reads_outstanding | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_sizes |

### 기록된 실행 명령

```sh
DEC=sw python tb/hbf/run.py read PL_LG=4
python tb/hbf/run.py read PL_LG=7
```

## 관련 배치·배선

[hbf_rd_port · accepted](PNR-hbf_rd_port.md)
