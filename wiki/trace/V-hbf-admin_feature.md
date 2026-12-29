# Read back the features firmware selects

**Micro Architecture Planning** · [MA-ADMIN · Management register file](../microarchitecture/MA-ADMIN.md)

`V-hbf-admin_feature` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

A supported setting must read back correctly. Reject unsupported values and preserve the previous setting.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/admin_feature)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [IP-hbf-admin_feature](IP-hbf-admin_feature.md) → V-hbf-admin_feature

## Source and evidence

[hbf_requirements.toml L198](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L198) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.44](../../raw/hbf.pdf#page=44)

Integration test · [Device management](SS-MGMT.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## 설계 기록 · 기능 설정과 조회

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [need/admin_feature](IP-hbf-admin_feature.md) → V-hbf-admin_feature

**검증 기준선 · pass**

모든 등록 문장에 유효한 시험이 있습니다.

지원 기능마다 설정한 값을 다시 읽어 일치시킨다. 예약 필드와 미지원 값은 지정 오류를 반환하고 기존 설정을 유지한다.

[별도 HBF RTL 검토](../lab.md) · tested

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/admin_feature_1495 | test/tb/hbf_csr/test_cmd.py::random_commands | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_feature |
| clause/admin_feature_1488 | test/tb/hbf_csr/test_cmd.py::unknown | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_feature |
| clause/admin_feature_1495 | test/tb/hbf_csr/test_regs.py::features | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_feature |
| clause/admin_feature_1520 | test/tb/hbf_csr/test_regs.py::features | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_feature |
| clause/admin_feature_1521 | test/tb/hbf_csr/test_regs.py::features | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_feature |
| clause/admin_feature_1522 | test/tb/hbf_csr/test_regs.py::features | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_feature |
| clause/admin_feature_1565 | test/tb/hbf_csr/test_regs.py::features | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_feature |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py cmd PL_LG=4 MGT=2
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md)
