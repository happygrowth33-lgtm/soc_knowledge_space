# Protect data across external resets

**Micro Architecture Planning** · [MA-CLK · Reference and identity capture](../microarchitecture/MA-CLK.md) · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md)

`V-hbf-resets` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Exercise each reset while requests are in flight. Preserve persistent data and keep stale responses out of the next session.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/resets)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [IP-hbf-resets](IP-hbf-resets.md) → V-hbf-resets

## Source and evidence

[hbf_requirements.toml L267](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L267) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.82](../../raw/hbf.pdf#page=82) · [HBF 0.7.0 p.89](../../raw/hbf.pdf#page=89)

Integration test · [Power and reset](SS-POWER.md)

### Physical targets

[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted

## 설계 기록 · 외부 리셋과 데이터 보존

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [need/resets](IP-hbf-resets.md) → V-hbf-resets

**검증 기준선 · gap**

입력 변경 1건

외부 리셋의 종류와 순서별로 진행 중인 요청·상태·영속 데이터를 확인한다. 대상 외 채널 간섭 및 이전 응답 혼입은 허용하지 않는다.

[별도 HBF RTL 검토](../lab.md) · older

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/resets_3509 | test/tb/hbf_blk/test_hbf_blk.py::resets | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/resets |
| clause/resets_3509 | test/tb/hbf_blk/test_hbf_blk.py::resets | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/resets |
| clause/resets_3509 | test/tb/hbf_blk/test_hbf_blk.py::resets | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/resets |
| clause/resets_3769 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/resets |
| clause/resets_3769 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/resets |
| clause/resets_3769 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/resets |
| clause/resets_3769 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/resets |
| clause/resets_3769 | test/tb/hbf_csr/test_regs.py::things_that_happen | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/resets |
| clause/resets_3769 | test/tb/hbf_die/test_review_rst.py::test_review_100mhz | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/resets |
| clause/resets_3769 | test/tb/hbf_die/test_review_rst.py::test_review_200mhz | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/resets |
| clause/resets_3769 | test/tb/hbf_die/test_rst.py::test_rst_clock | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/resets |
| clause/resets_3527 | test/tb/hbf_die/test_rst.py::test_rst_marks | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/resets |
| clause/resets_3769 | test/tb/hbf_die/test_rst.py::test_rst_marks | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/resets |
| clause/resets_3524 | test/tb/hbf_die/test_rst.py::test_rst_pins | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/resets |
| clause/resets_3530 | test/tb/hbf_die/test_rst.py::test_rst_pins | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/resets |
| clause/resets_771 | test/tb/hbf_die/test_rst.py::test_rst_pins | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/resets |
| clause/resets_3769 | test/tb/hbf_die/test_rst.py::test_rst_random | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/resets |
| clause/resets_3527 | test/tb/hbf_die/test_rst.py::test_rst_twice | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/resets |

### 기록된 실행 명령

```sh
SEED=1-10 CASE=resets python tb/hbf_blk/run.py blk PL_LG=4
SEED=1-3 python tb/hbf_blk/run.py blk PL_LG=4
SEED=11-14 CASE=random|resets|settings python tb/hbf_blk/run.py blk PL_LG=4
SEED=1-20 CASE='states|arithmetic' python tb/hbf_boot/run.py therm
SEED=1-20 CASE='states|arithmetic' python tb/hbf_boot/run.py therm NCH=8
python tb/hbf_boot/run.py therm
python tb/hbf_boot/run.py therm NCH=8
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
python tb/hbf_die/run.py review
python tb/hbf_die/run.py rst NCH=3
```

## 관련 배치·배선

[hbf_die_aon · accepted](PNR-hbf_die_aon.md)
