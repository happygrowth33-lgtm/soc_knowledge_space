# Bring each channel to Ready

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md) · [MA-RAILS · Power sequencing](../microarchitecture/MA-RAILS.md) · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md)

`V-hbf-power_up` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Apply power, clocks and resets in order. Hold traffic until the channel and link have both completed startup.

**Original review note** · A startup test stopped before the link was ready. Later startup tests covered a narrower setup. Repeat the original sequence across the stack.

**Baseline · Blocked** · [Open in the dashboard](../../index.html#req/need/power_up)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [IP-hbf-power_up](IP-hbf-power_up.md) → V-hbf-power_up

## Source and evidence

[hbf_requirements.toml L279](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L279) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) · [HBF 0.7.0 p.70](../../raw/hbf.pdf#page=70) · [HBF 0.7.0 p.80](../../raw/hbf.pdf#page=80) · [HBF 0.7.0 p.81](../../raw/hbf.pdf#page=81) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) · [HBF 0.7.0 p.83](../../raw/hbf.pdf#page=83) · [HBF 0.7.0 p.84](../../raw/hbf.pdf#page=84) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85)

Integration test · [Power and reset](SS-POWER.md)

### Physical targets

[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted<br>[hbf_boot](PNR-hbf_boot.md) · Block accepted

## 29 December engineering test

**Scenario passed** · The power sequence, missing-step checks and READY tests passed. Two real channel RTL instances reached READY 144,400 ns after link startup in the reduced integration setup.

**Still open** · Validate real supply ramps, clock tolerances, voltage corners and production channel geometry.

[Run evidence](../../runs/2026-12-29-retry/README.md#startup) · [All follow-ups](../retests.md)

## Read directory measurements

Each row covers the stated stimulus. Some platforms replay the same vectors.

| Platform | What ran | Result |
| --- | --- | --- |
| [DIR-CHANNEL](../../runs/2026-12-30-directory/sim/channel.log) · Verilator | Exercise reset, link loss, page failures and reads during rewrites in a reduced channel. | 9/9 tests |

[Grant probe](../../runs/2026-12-30-directory/README.md) · [Timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 전원 인가와 READY 진입

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [need/power_up](IP-hbf-power_up.md) → V-hbf-power_up

**검증 기준선 · blocked**

finding/own.1 · tb/hbf_die/test_die_link.py::test_link_start in run.py stack / tb/hbf_die/test_die_link.py::test_link_start in run.py npu

허용 전원 및 리셋 순서를 시도하여 READY와 실제 거래 가능 시점을 확인한다. 기동 교착 또는 준비 전 수락은 0건이어야 한다.

[별도 HBF RTL 검토](../lab.md) · older

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/power_up_3607 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/power_up |
| clause/power_up_3607 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/power_up |
| clause/power_up_3607 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/power_up |
| clause/power_up_3607 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/power_up |
| clause/power_up_3494 | test/tb/hbf_die/test_review_rst.py::test_review_100mhz | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/power_up |
| clause/power_up_3629 | test/tb/hbf_die/test_review_rst.py::test_review_100mhz | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/power_up |
| clause/power_up_3629 | test/tb/hbf_die/test_review_rst.py::test_review_200mhz | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/power_up |
| clause/power_up_3494 | test/tb/hbf_die/test_rst.py::test_rst_pins | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/power_up |
| clause/power_up_3629 | test/tb/hbf_die/test_rst.py::test_rst_tables | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/power_up |
| clause/power_up_983 | test/tb/hbf_die/test_rst.py::test_rst_types | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/power_up |

### 기록된 실행 명령

```sh
SEED=1-20 CASE='states|arithmetic' python tb/hbf_boot/run.py therm
SEED=1-20 CASE='states|arithmetic' python tb/hbf_boot/run.py therm NCH=8
python tb/hbf_boot/run.py therm
python tb/hbf_boot/run.py therm NCH=8
python tb/hbf_die/run.py review
python tb/hbf_die/run.py rst NCH=3
```

## 관련 배치·배선

[hbf_die_aon · accepted](PNR-hbf_die_aon.md) / [hbf_boot · accepted](PNR-hbf_boot.md)
