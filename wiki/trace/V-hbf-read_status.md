# Tell the host when read data is safe to use

`V-hbf-read_status` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Distinguish a corrected read from lost data, a blocked request or an invalid address. Moving a page during a retry must never turn a good read into a loss report.

**Original review note** · A read could report data loss during a page move. Repeat the test with a host rewrite between attempts.

**Baseline · Blocked** · [Open in the dashboard](../../index.html#req/need/read_status)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → [IP-hbf-read_status](IP-hbf-read_status.md) → V-hbf-read_status

## Source and evidence

[hbf_requirements.toml L84](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L84) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.57](../../raw/hbf.pdf#page=57) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118) · [HBF 0.7.0 p.119](../../raw/hbf.pdf#page=119) · [HBF 0.7.0 p.120](../../raw/hbf.pdf#page=120) · [HBF 0.7.0 p.121](../../raw/hbf.pdf#page=121)

Integration test · [Host reads](SS-READ.md)

### Physical targets

[hbf_rd_port](PNR-hbf_rd_port.md) · Block accepted<br>[hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## 29 December engineering test

**Scenario passed** · The old directed test ended with a spurious 0x4. The repaired case returned 64 OK beats with the replacement bytes. The read_codes and lost_pages regressions passed.

**Still open** · Repeat the complete status matrix under concurrent traffic, tag eviction and multiple channel configurations.

[Run evidence](../../runs/2026-12-29-retry/README.md#retry) · [All follow-ups](../retests.md)

## Read directory measurements · 2026-12-30

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [Verilator](../../runs/2026-12-30-directory/sim/read.log) | Run 30 read-path tests on 128 planes with the RTL BCH decoder for each of four seeds. | 120/120 tests |
| [Verilator](../../runs/2026-12-30-directory/sim/move.log) | Exercise page moves, verify the new payload and check both loss counters. | 9/9 tests |
| [Verilator](../../runs/2026-12-30-directory/sim/channel.log) | Exercise reset, link loss, page failures and reads during rewrites in a reduced channel. | 9/9 tests |

[RTL, configuration and limits](../../runs/2026-12-30-directory/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 읽기 상태 코드와 오류 보고

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → [need/read_status](IP-hbf-read_status.md) → V-hbf-read_status

**검증 기준선 · blocked**

finding/own.2 · tb/hbf_top/test_hbf_top_move.py::level_kept / tb/hbf_top/test_hbf_top_move.py::two_wait / tb/hbf_top/test_hbf_top_move.py::false_losses

주소·필드·열 제한·정정·유실 상태를 각각 주입하여 데이터 유무와 상태 코드를 대조한다. 재시도 중 블록 이동에서 허위 유실이 없어야 한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/read_status_2325 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_status |
| clause/read_status_2325 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_status |
| clause/read_status_2332 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_status |
| clause/read_status_2332 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_status |
| clause/read_status_2387 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_status |
| clause/read_status_2387 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_status |
| clause/read_status_2341 | test/tb/hbf/test_hbf_read.py::retry_by_base_die | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_status |
| clause/read_status_2341 | test/tb/hbf/test_hbf_read.py::retry_by_base_die | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_status |
| clause/read_status_2380 | test/tb/hbf/test_hbf_read.py::retry_by_host | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_status |
| clause/read_status_2380 | test/tb/hbf/test_hbf_read.py::retry_by_host | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_status |
| clause/read_status_2401 | test/tb/hbf/test_hbf_read.py::throttle_severe | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_status |
| clause/read_status_2401 | test/tb/hbf/test_hbf_read.py::throttle_severe | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_status |
| clause/read_status_2408 | test/tb/hbf/test_hbf_read.py::unfinished_writes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_status |
| clause/read_status_2408 | test/tb/hbf/test_hbf_read.py::unfinished_writes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/read_status |
| clause/read_status_2325 | test/tb/hbf_blk/test_hbf_blk.py::spare_blocks | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/read_status |
| clause/read_status_2327 | test/tb/hbf_csr/test_route.py::not_ready | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/read_status |
| clause/read_status_2401 | test/tb/hbf_csr/test_route.py::severe | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/read_status |

### 기록된 실행 명령

```sh
DEC=sw python tb/hbf/run.py read PL_LG=4
python tb/hbf/run.py read PL_LG=7
SEED=1-3 python tb/hbf_blk/run.py blk PL_LG=4
python tb/hbf_csr/run.py route PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_rd_port · accepted](PNR-hbf_rd_port.md) / [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)
