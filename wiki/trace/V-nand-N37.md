# Change the wear-leveling policy safely

**Micro Architecture Planning** · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`V-nand-N37` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Switch modes while the device is active. Check that only permitted moves occur and data remains intact.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N37)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [IP-nand-N37](IP-nand-N37.md) → V-nand-N37

## Source and evidence

[hbf_die.md L52](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L52)

Integration test · [Block management](SS-FTL.md)

### Physical targets

[hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## 설계 기록 · 마모 분산 모드 전환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [nand/N37](IP-nand-N37.md) → V-nand-N37

**검증 기준선 · pass**

지정한 세부 조건 충족 · 불량·수명·보존

WLS 설정별 반복 쓰기에서 선택된 물리 블록을 기준표와 비교한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/wear_3071 | test/tb/hbf_blk/test_hbf_blk.py::host_levels | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/wear |
| clause/wear_3069 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/wear |
| clause/wear_3069 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/wear |
| clause/wear_3069 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/wear |
| clause/wear_3067 | test/tb/hbf_csr/test_regs.py::every_bit | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/wear |
| clause/wear_3067 | test/tb/hbf_csr/test_regs.py::features | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/wear |

### 기록된 실행 명령

```sh
SEED=1-3 python tb/hbf_blk/run.py blk PL_LG=4
SEED=11-14 CASE=random|resets|settings python tb/hbf_blk/run.py blk PL_LG=4
SEED=4-10 CASE=random|settings_at python tb/hbf_blk/run.py blk PL_LG=4
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)
