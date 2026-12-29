# Correct recoverable errors and report lost data

**Micro Architecture Planning** · [MA-READ-ECC · Tagged ECC pipeline](../microarchitecture/MA-READ-ECC.md)

`V-hbf-ecc` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Return the original data within the correction limit. Report an uncorrectable read reliably and back the residual error target with measurements.

**Original review note** · Moving a page during a retry caused the controller to report good data as lost. Verify the page version across retries.

**Baseline · Blocked** · [Open in the dashboard](../../index.html#req/need/ecc)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → [IP-hbf-ecc](IP-hbf-ecc.md) → V-hbf-ecc

## Source and evidence

[hbf_requirements.toml L136](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L136) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.57](../../raw/hbf.pdf#page=57) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106)

Integration test · [Error correction and retry](SS-ECC.md)

### Physical targets

[hbf_ecc_dec](PNR-hbf_ecc_dec.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed

## 29 December engineering test

**Partial** · The channel corrected the retry sequence and passed the read status and lost-page tests. No healthy page was retired in the directed rewrite cases.

**Still open** · Measure residual errors and retention on selected NAND. The KV260 emulates the sense result.

[Run evidence](../../runs/2026-12-29-retry/README.md#retry) · [All follow-ups](../retests.md)

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · Verilator | Run 30 read-path tests with the RTL BCH decoder on 128 planes for each of seeds 5–8. | 120/120 tests |
| [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · Verilator | Run 30 read-path tests on 128 planes with the RTL BCH decoder for each of four seeds. | 120/120 tests |
| [DIR-MOVE](../../runs/2026-12-30-directory/sim/move.log) · Verilator | Exercise page moves, verify the new payload and check both loss counters. | 9/9 tests |
| [DIR-CHANNEL](../../runs/2026-12-30-directory/sim/channel.log) · Verilator | Exercise reset, link loss, page failures and reads during rewrites in a reduced channel. | 9/9 tests |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Cancellation and retry](../../runs/2026-12-30-cloud/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 오류 정정과 비트 손실률

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → [need/ecc](IP-hbf-ecc.md) → V-hbf-ecc

**검증 기준선 · blocked**

finding/own.2 · tb/hbf_top/test_hbf_top_move.py::level_kept / tb/hbf_top/test_hbf_top_move.py::two_wait / tb/hbf_top/test_hbf_top_move.py::false_losses

정정 범위 안에서는 원 데이터와 동일하고 초과 시 유실을 보고한다. 목표 오류율의 통계 근거와 재시도·페이지 이동 시 유실 보고를 확인한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/ecc_2341 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/ecc |
| clause/ecc_2341 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/ecc |
| clause/ecc_2352 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/ecc |
| clause/ecc_2352 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/ecc |
| clause/ecc_2387 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/ecc |
| clause/ecc_2387 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/ecc |
| clause/ecc_696 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/ecc |
| clause/ecc_696 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/ecc |
| clause/ecc_695 | test/tb/hbf/test_hbf_read.py::mixed | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/ecc |
| clause/ecc_695 | test/tb/hbf/test_hbf_read.py::mixed | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/ecc |
| clause/ecc_695_2 | test/tb/hbf_wr/test_hbf_wr.py::storm_plain | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/ecc |

### 기록된 실행 명령

```sh
DEC=sw python tb/hbf/run.py read PL_LG=4
python tb/hbf/run.py read PL_LG=7
SEED=1 python tb/hbf_wr/run.py write
```

## 관련 배치·배선

[hbf_ecc_dec · accepted](PNR-hbf_ecc_dec.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)
