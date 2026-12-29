# Swap zones without mixing up their data

**Micro Architecture Planning** · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`V-hbf-zones` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check addresses, data and erase counts after a swap. Reject an invalid swap without changing either zone.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/need/zones)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [IP-hbf-zones](IP-hbf-zones.md) → V-hbf-zones

## Source and evidence

[hbf_requirements.toml L172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L172) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.48](../../raw/hbf.pdf#page=48) · [HBF 0.7.0 p.49](../../raw/hbf.pdf#page=49) · [HBF 0.7.0 p.117](../../raw/hbf.pdf#page=117) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118)

Integration test · [Block management](SS-FTL.md)

### Physical targets

[hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## 설계 기록 · 영역 교환과 소거 횟수

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [need/zones](IP-hbf-zones.md) → V-hbf-zones

**검증 기준선 · pass**

모든 등록 문장에 유효한 시험이 있습니다.

두 영역의 교환 전후 주소·소거 횟수·데이터를 대조한다. 불법 교환은 상태를 바꾸지 않으며 동시 읽기에서 다른 영역의 데이터가 나오지 않아야 한다.

[별도 HBF RTL 검토](../lab.md) · tested

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/zones_1766 | test/tb/hbf_blk/test_hbf_blk.py::jobs | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/zones |
| clause/zones_4964 | test/tb/hbf_blk/test_hbf_blk.py::jobs | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/zones |
| clause/zones_4969 | test/tb/hbf_csr/test_cmd.py::exchange_waits_for_reads | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/zones |
| clause/zones_1837 | test/tb/hbf_csr/test_cmd.py::random_commands | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/zones |
| clause/zones_1764 | test/tb/hbf_csr/test_cmd.py::remap | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/zones |
| clause/zones_1811 | test/tb/hbf_csr/test_cmd.py::remap | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/zones |
| clause/zones_1835 | test/tb/hbf_csr/test_cmd.py::remap | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/zones |
| clause/zones_1837 | test/tb/hbf_csr/test_cmd.py::remap | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/zones |
| clause/zones_4964 | test/tb/hbf_csr/test_regs.py::after_reset | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/zones |
| clause/zones_4965 | test/tb/hbf_csr/test_regs.py::blocks_and_zones | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/zones |

### 기록된 실행 명령

```sh
SEED=1-3 python tb/hbf_blk/run.py blk PL_LG=4
python tb/hbf_csr/run.py cmd PL_LG=4 MGT=2
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)
