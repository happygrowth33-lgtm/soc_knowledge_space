# Erase exactly the requested region

**Micro Architecture Planning** · [MA-ER-SEC · Management erase sequencer](../microarchitecture/MA-ER-SEC.md) · [MA-UPDATE · Firmware and data protection](../microarchitecture/MA-UPDATE.md)

`V-hbf-admin_erase` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Remove old data from the selected channel or zone. Check concurrent reads and verify that other regions remain unchanged.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/admin_erase)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [IP-hbf-admin_erase](IP-hbf-admin_erase.md) → V-hbf-admin_erase

## Source and evidence

[hbf_requirements.toml L204](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L204) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.45](../../raw/hbf.pdf#page=45) · [HBF 0.7.0 p.46](../../raw/hbf.pdf#page=46) · [HBF 0.7.0 p.124](../../raw/hbf.pdf#page=124)

Integration test · [Device management](SS-MGMT.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## 설계 기록 · 보안 소거

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [need/admin_erase](IP-hbf-admin_erase.md) → V-hbf-admin_erase

**검증 기준선 · pass**

모든 등록 문장에 유효한 시험이 있습니다.

지정 채널·영역의 소거 범위, 동시 읽기 처리와 완료 상태를 확인한다. 지워야 할 기존 데이터가 남거나 다른 채널이 변하면 실패다.

[별도 HBF RTL 검토](../lab.md) · tested

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/admin_erase_1586 | test/tb/hbf_blk/test_hbf_blk.py::jobs | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/admin_erase |
| clause/admin_erase_1621 | test/tb/hbf_blk/test_hbf_blk.py::jobs | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/admin_erase |
| clause/admin_erase_1625_2 | test/tb/hbf_blk/test_hbf_blk.py::jobs | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/admin_erase |
| clause/admin_erase_5267 | test/tb/hbf_blk/test_hbf_blk.py::jobs | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/admin_erase |
| clause/admin_erase_1625_2 | test/tb/hbf_blk/test_hbf_blk.py::page_0_beside_an_erase | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/admin_erase |
| clause/admin_erase_1586 | test/tb/hbf_csr/test_cmd.py::erase | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_erase |
| clause/admin_erase_1622 | test/tb/hbf_csr/test_cmd.py::erase | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_erase |
| clause/admin_erase_1624 | test/tb/hbf_csr/test_cmd.py::erase | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_erase |
| clause/admin_erase_1625 | test/tb/hbf_csr/test_cmd.py::erase | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_erase |
| clause/admin_erase_1627 | test/tb/hbf_csr/test_cmd.py::erase | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_erase |
| clause/admin_erase_1621 | test/tb/hbf_csr/test_cmd.py::erase_and_reset | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_erase |
| clause/admin_erase_1627 | test/tb/hbf_csr/test_cmd.py::erase_and_reset | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_erase |
| clause/admin_erase_1624 | test/tb/hbf_csr/test_cmd.py::random_commands | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_erase |
| clause/admin_erase_5268 | test/tb/hbf_wr/test_hbf_wr.py::storm_worn | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/admin_erase |

### 기록된 실행 명령

```sh
SEED=1-3 python tb/hbf_blk/run.py blk PL_LG=4
python tb/hbf_csr/run.py cmd PL_LG=4 MGT=2
SEED=1 python tb/hbf_wr/run.py write
```

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md)
