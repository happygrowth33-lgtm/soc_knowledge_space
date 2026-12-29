# Keep both paths to a register consistent

**Micro Architecture Planning** · [MA-ADMIN · Management register file](../microarchitecture/MA-ADMIN.md) · [MA-ER-SEC · Management erase sequencer](../microarchitecture/MA-ER-SEC.md)

`V-hbf-admin_reg` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare mainband and sideband access to the same register. Test read-only fields, invalid addresses and the always-on region.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/admin_reg)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [IP-hbf-admin_reg](IP-hbf-admin_reg.md) → V-hbf-admin_reg

## Source and evidence

[hbf_requirements.toml L229](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L229) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.45](../../raw/hbf.pdf#page=45) · [HBF 0.7.0 p.51](../../raw/hbf.pdf#page=51) · [HBF 0.7.0 p.52](../../raw/hbf.pdf#page=52) · [HBF 0.7.0 p.53](../../raw/hbf.pdf#page=53) · [HBF 0.7.0 p.69](../../raw/hbf.pdf#page=69)

Integration test · [Device management](SS-MGMT.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## 설계 기록 · 메인밴드 레지스터 접근

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [need/admin_reg](IP-hbf-admin_reg.md) → V-hbf-admin_reg

**검증 기준선 · gap**

근거 부족 1건

메인밴드 관리 명령과 사이드밴드에서 상시 전원·MMIO 레지스터를 대조하고 접근권한·읽기 전용·불법 주소 처리를 확인한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/admin_reg_1627 | test/tb/hbf_csr/test_cmd.py::nobody_answers | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_reg |
| clause/admin_reg_1933 | test/tb/hbf_csr/test_regs.py::after_reset | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_reg |
| clause/admin_reg_1941 | test/tb/hbf_csr/test_regs.py::after_reset | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_reg |
| clause/admin_reg_1941 | test/tb/hbf_csr/test_regs.py::blocks_and_zones | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_reg |
| clause/admin_reg_1970 | test/tb/hbf_csr/test_regs.py::bursts | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_reg |
| clause/admin_reg_1933 | test/tb/hbf_csr/test_regs.py::every_bit | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_reg |
| clause/admin_reg_2926 | test/tb/hbf_csr/test_regs.py::the_same_register_at_the_same_time | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_reg |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py cmd PL_LG=4 MGT=2
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md)
