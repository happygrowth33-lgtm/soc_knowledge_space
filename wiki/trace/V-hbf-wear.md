# Spread erase cycles across blocks

**Micro Architecture Planning** · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`V-hbf-wear` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check automatic, host-managed and disabled wear leveling. Every valid address must still return the same data after a move.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/wear)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [IP-hbf-wear](IP-hbf-wear.md) → V-hbf-wear

## Source and evidence

[hbf_requirements.toml L166](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L166) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [HBF 0.7.0 p.76](../../raw/hbf.pdf#page=76) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.117](../../raw/hbf.pdf#page=117) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118)

Integration test · [Block management](SS-FTL.md)

### Physical targets

[hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## 설계 기록 · 마모 평준화

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [need/wear](IP-hbf-wear.md) → V-hbf-wear

**검증 기준선 · gap**

입력 변경 1건

자동·호스트 주도·비활성 설정별로 이동 허용 여부와 소거 횟수를 검증한다. 이동 후 전 주소의 데이터가 보존돼야 한다.

[별도 HBF RTL 검토](../lab.md) · older

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/wear_3071 | test/tb/hbf_blk/test_hbf_blk.py::host_levels | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/wear |
| clause/wear_3069 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/wear |
| clause/wear_3069 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/wear |
| clause/wear_3069 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/wear |
| clause/wear_3304 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/wear |
| clause/wear_3304 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/wear |
| clause/wear_3304 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/wear |
| clause/wear_3295 | test/tb/hbf_csr/test_regs.py::after_reset | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/wear |
| clause/wear_3067 | test/tb/hbf_csr/test_regs.py::every_bit | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/wear |
| clause/wear_3295 | test/tb/hbf_csr/test_regs.py::every_bit | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/wear |
| clause/wear_3067 | test/tb/hbf_csr/test_regs.py::features | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/wear |
| clause/wear_3304 | test/tb/hbf_csr/test_regs.py::state_of_the_hardware | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/wear |
| clause/wear_4958 | test/tb/hbf_wr/test_hbf_wr.py::storm_plain | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/wear |

### 기록된 실행 명령

```sh
SEED=1-3 python tb/hbf_blk/run.py blk PL_LG=4
SEED=11-14 CASE=random|resets|settings python tb/hbf_blk/run.py blk PL_LG=4
SEED=4-10 CASE=random|settings_at python tb/hbf_blk/run.py blk PL_LG=4
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
SEED=1 python tb/hbf_wr/run.py write
```

## 관련 배치·배선

[hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)
