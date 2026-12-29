# Read the latest write to an address

**Micro Architecture Planning** · [MA-COHERENCE · Read-after-write ordering](../microarchitecture/MA-COHERENCE.md)

`V-hbf-raw` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Return the new data or report a pending write with 0xA. Never return an older copy as a successful read.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/raw)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → [IP-hbf-raw](IP-hbf-raw.md) → V-hbf-raw

## Source and evidence

[hbf_requirements.toml L96](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L96) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59)

Integration test · [Host reads](SS-READ.md)

### Physical targets

[hbf_rd_dir](PNR-hbf_rd_dir.md) · Block accepted · review needed<br>[hbf_route](PNR-hbf_route.md) · Block accepted<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · Verilator | Run 30 read-path tests with the RTL BCH decoder on 128 planes for each of seeds 5–8. | 120/120 tests |
| [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · Verilator | Run 30 read-path tests on 128 planes with the RTL BCH decoder for each of four seeds. | 120/120 tests |
| [DIR-CHANNEL](../../runs/2026-12-30-directory/sim/channel.log) · Verilator | Exercise reset, link loss, page failures and reads during rewrites in a reduced channel. | 9/9 tests |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Cancellation and retry](../../runs/2026-12-30-cloud/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 쓰기 후 읽기의 일관성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-READ](SS-READ.md) → [need/raw](IP-hbf-raw.md) → V-hbf-raw

**검증 기준선 · gap**

일부 경로만 확인 · 대기와 포워딩 경로가 있으나 버퍼 대기 읽기 및 분할 쓰기가 겹칠 때 사양 편차가 있다.

같은 페이지의 읽기와 쓰기를 교차한다. 완료 쓰기는 후속 읽기에 반영되고 선행 읽기는 뒤따른 쓰기로 값이 바뀌지 않아야 한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/raw_2305_3 | test/tb/hbf/test_hbf_read.py::forgotten_copies | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/raw |
| clause/raw_2305_3 | test/tb/hbf/test_hbf_read.py::forgotten_copies | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/raw |
| clause/raw_2307 | test/tb/hbf/test_hbf_read.py::unfinished_writes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/raw |
| clause/raw_2307 | test/tb/hbf/test_hbf_read.py::unfinished_writes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/raw |
| clause/raw_2305_3 | test/tb/hbf/test_hbf_read.py::writer | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/raw |
| clause/raw_2305_3 | test/tb/hbf/test_hbf_read.py::writer | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/raw |
| clause/raw_2305 | test/tb/hbf_csr/test_cmd.py::read_behind_a_write_behind_an_exchange | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/raw |
| clause/raw_2305 | test/tb/hbf_csr/test_route.py::read_after_write | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/raw |
| clause/raw_2305 | test/tb/hbf_csr/test_route.py::read_behind_a_queue_of_writes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/raw |
| clause/raw_2305 | test/tb/hbf_csr/test_route.py::read_beside_a_write | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/raw |
| clause/raw_2309 | test/tb/hbf_csr/test_route.py::read_does_not_wait_for_ever | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/raw |
| clause/raw_2309_2 | test/tb/hbf_wr/test_hbf_wr.py::warm_reset | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/raw |

### 기록된 실행 명령

```sh
DEC=sw python tb/hbf/run.py read PL_LG=4
python tb/hbf/run.py read PL_LG=7
python tb/hbf_csr/run.py cmd PL_LG=4 MGT=2
python tb/hbf_csr/run.py route PL_LG=4 MGT=2
SEED=1 python tb/hbf_wr/run.py write
```

## 관련 배치·배선

[hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_route · accepted](PNR-hbf_route.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)
