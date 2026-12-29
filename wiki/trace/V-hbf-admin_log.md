# Keep accurate health and error logs

**Micro Architecture Planning** · [MA-LOG · Channel event capture](../microarchitecture/MA-LOG.md)

`V-hbf-admin_log` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare event counts and timestamps with the injected events. Check saturation, snapshots and clearing while traffic continues.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/admin_log)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [IP-hbf-admin_log](IP-hbf-admin_log.md) → V-hbf-admin_log

## Source and evidence

[hbf_requirements.toml L210](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L210) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.46](../../raw/hbf.pdf#page=46) · [HBF 0.7.0 p.47](../../raw/hbf.pdf#page=47)

Integration test · [Device management](SS-MGMT.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## 설계 기록 · 상태와 오류 로그

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [need/admin_log](IP-hbf-admin_log.md) → V-hbf-admin_log

**검증 기준선 · gap**

근거 부족 1건

접근·정정·유실·실패·소거·예비 수·시간을 독립 계수하고 로그의 값, 포화, 지우기와 읽기 일관성을 대조한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/admin_log_1650 | test/tb/hbf_csr/test_cmd.py::log_pages | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_log |
| clause/admin_log_1676 | test/tb/hbf_csr/test_cmd.py::log_pages | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_log |
| clause/admin_log_1678 | test/tb/hbf_csr/test_cmd.py::log_pages | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_log |
| clause/admin_log_1676 | test/tb/hbf_csr/test_cmd.py::random_commands | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_log |
| clause/admin_log_1678 | test/tb/hbf_csr/test_cmd.py::random_commands | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_log |
| clause/admin_log_1648 | test/tb/hbf_csr/test_log.py::all_at_once | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_log |
| clause/admin_log_1648 | test/tb/hbf_csr/test_log.py::errors_of_all_sources | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_log |
| clause/admin_log_1649 | test/tb/hbf_csr/test_log.py::link_log | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_log |
| clause/admin_log_1648_2 | test/tb/hbf_csr/test_log.py::reset_at_any_time | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_log |
| clause/admin_log_1648 | test/tb/hbf_csr/test_log.py::ring | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_log |
| clause/admin_log_1679 | test/tb/hbf_csr/test_log.py::smart_log | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_log |
| clause/admin_log_1650 | test/tb/hbf_csr/test_log.py::snapshots_by_the_clock | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_log |
| clause/admin_log_1650 | test/tb/hbf_csr/test_log.py::telemetry | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_log |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py cmd PL_LG=4 MGT=2
python tb/hbf_csr/run.py log PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md)
