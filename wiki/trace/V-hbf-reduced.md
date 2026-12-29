# Remember which blocks have retired

**Micro Architecture Planning** · [MA-BLOCK · Bad-block retirement](../microarchitecture/MA-BLOCK.md)

`V-hbf-reduced` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the retirement map and usable capacity before and after a restart. Reject every access to a retired address.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/reduced)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [IP-hbf-reduced](IP-hbf-reduced.md) → V-hbf-reduced

## Source and evidence

[hbf_requirements.toml L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L160) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.50](../../raw/hbf.pdf#page=50) · [HBF 0.7.0 p.51](../../raw/hbf.pdf#page=51) · [HBF 0.7.0 p.62](../../raw/hbf.pdf#page=62) · [HBF 0.7.0 p.76](../../raw/hbf.pdf#page=76) · [HBF 0.7.0 p.120](../../raw/hbf.pdf#page=120) · [HBF 0.7.0 p.121](../../raw/hbf.pdf#page=121)

Integration test · [Block management](SS-FTL.md)

### Physical targets

[hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## 설계 기록 · 퇴역 블록 지도 유지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [need/reduced](IP-hbf-reduced.md) → V-hbf-reduced

**검증 기준선 · gap**

입력 변경 1건

퇴역 전후 및 재기동 후 비트맵과 가용 용량을 참조 지도와 대조한다. 퇴역 주소 접근은 모두 거부한다.

[별도 HBF RTL 검토](../lab.md) · tested

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/reduced_1857 | test/tb/hbf_csr/test_cmd.py::bist_and_capacity | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/reduced |
| clause/reduced_1899 | test/tb/hbf_csr/test_cmd.py::bist_and_capacity | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/reduced |
| clause/reduced_1901 | test/tb/hbf_csr/test_cmd.py::bist_and_capacity | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/reduced |
| clause/reduced_1921 | test/tb/hbf_csr/test_cmd.py::bist_and_capacity | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/reduced |
| clause/reduced_1901 | test/tb/hbf_csr/test_cmd.py::random_commands | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/reduced |
| clause/reduced_3310 | test/tb/hbf_csr/test_regs.py::state_of_the_hardware | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/reduced |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py cmd PL_LG=4 MGT=2
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)
