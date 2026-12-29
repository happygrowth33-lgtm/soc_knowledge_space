# Restart a channel from firmware

**Micro Architecture Planning** · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md)

`V-hbf-soft_reset` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Exercise each supported BUCR reset. Check pending requests, retained data, link recovery and the first operation after restart.

**Original review note** · The original startup test blocked reset verification. Repeat it with traffic in flight and check each channel after reset.

**Baseline · Blocked** · [Open in the dashboard](../../index.html#req/need/soft_reset)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [IP-hbf-soft_reset](IP-hbf-soft_reset.md) → V-hbf-soft_reset

## Source and evidence

[hbf_requirements.toml L273](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L273) · [HBF 0.7.0 p.73](../../raw/hbf.pdf#page=73)

Integration test · [Power and reset](SS-POWER.md)

### Physical targets

[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted

## 29 December engineering test

**Scenario passed** · The three BUCR types, resets with pending commands, warm reset and reset before READY passed in the recorded benches. The two-channel test read back data after reset.

**Still open** · Repeat at full scale with the target PHY and production flash timings.

[Run evidence](../../runs/2026-12-29-retry/README.md#startup) · [All follow-ups](../retests.md)

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [DIR-CHANNEL](../../runs/2026-12-30-directory/sim/channel.log) · Verilator | Exercise reset, link loss, page failures and reads during rewrites in a reduced channel. | 9/9 tests |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 레지스터를 통한 리셋

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [need/soft_reset](IP-hbf-soft_reset.md) → V-hbf-soft_reset

**검증 기준선 · blocked**

finding/own.1 · tb/hbf_die/test_die_link.py::test_link_start in run.py stack / tb/hbf_die/test_die_link.py::test_link_start in run.py npu

BUCR의 모든 지원 리셋 종류에서 명령 중단, 데이터 보존, 링크 재기동 및 정상 서비스 복귀를 반복 확인한다.

[별도 HBF RTL 검토](../lab.md) · older

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/soft_reset_3112 | test/tb/hbf_csr/test_cmd.py::reset_command | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/soft_reset |
| clause/soft_reset_3112_2 | test/tb/hbf_csr/test_cmd.py::reset_command | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/soft_reset |
| clause/soft_reset_3112_3 | test/tb/hbf_csr/test_cmd.py::reset_command | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/soft_reset |
| clause/soft_reset_3115 | test/tb/hbf_csr/test_cmd.py::reset_command | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/soft_reset |
| clause/soft_reset_3115 | test/tb/hbf_csr/test_regs.py::every_bit | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/soft_reset |
| clause/soft_reset_3112_2 | test/tb/hbf_die/test_review_rst.py::test_review_100mhz | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/soft_reset |
| clause/soft_reset_3112_2 | test/tb/hbf_die/test_review_rst.py::test_review_200mhz | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/soft_reset |
| clause/soft_reset_3112_2 | test/tb/hbf_die/test_rst.py::test_rst_pairs | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/soft_reset |
| clause/soft_reset_3112_2 | test/tb/hbf_die/test_rst.py::test_rst_random | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/soft_reset |
| clause/soft_reset_3118 | test/tb/hbf_die/test_rst.py::test_rst_types | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/soft_reset |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py cmd PL_LG=4 MGT=2
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
python tb/hbf_die/run.py review
python tb/hbf_die/run.py rst NCH=3
```

## 관련 배치·배선

[hbf_die_aon · accepted](PNR-hbf_die_aon.md)
