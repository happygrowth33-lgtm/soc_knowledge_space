# Replace bad blocks and report any loss of capacity

**Micro Architecture Planning** · [MA-BLOCK · Bad-block retirement](../microarchitecture/MA-BLOCK.md) · [MA-READ-RETRY · Read retry and remap](../microarchitecture/MA-READ-RETRY.md)

`V-hbf-bad_blocks` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Handle factory defects and failures during use. Assign each spare once and report retired addresses when spares run out.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/bad_blocks)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [IP-hbf-bad_blocks](IP-hbf-bad_blocks.md) → V-hbf-bad_blocks

## Source and evidence

[hbf_requirements.toml L154](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L154) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61) · [HBF 0.7.0 p.62](../../raw/hbf.pdf#page=62) · [HBF 0.7.0 p.120](../../raw/hbf.pdf#page=120) · [HBF 0.7.0 p.121](../../raw/hbf.pdf#page=121) · [HBF 0.7.0 p.123](../../raw/hbf.pdf#page=123)

Integration test · [Block management](SS-FTL.md)

### Physical targets

[hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## 설계 기록 · 불량 블록 교체와 퇴역

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [need/bad_blocks](IP-hbf-bad_blocks.md) → V-hbf-bad_blocks

**검증 기준선 · gap**

근거 부족 1건 · 입력 변경 1건

공장 불량 및 동작 중 고장을 주입한다. 대체 블록의 중복 할당이 없고 예비 블록 소진 시 퇴역 주소와 용량이 맞아야 한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/bad_blocks_560 | test/tb/hbf_blk/test_hbf_blk.py::host_levels | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/bad_blocks |
| clause/bad_blocks_560_2 | test/tb/hbf_blk/test_hbf_blk.py::jobs | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/bad_blocks |
| clause/bad_blocks_5103 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/bad_blocks |
| clause/bad_blocks_5103 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/bad_blocks |
| clause/bad_blocks_5103 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/bad_blocks |
| clause/bad_blocks_5213 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/bad_blocks |
| clause/bad_blocks_5213 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/bad_blocks |
| clause/bad_blocks_5213 | test/tb/hbf_blk/test_hbf_blk.py::random_traffic | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/bad_blocks |
| clause/bad_blocks_2527 | test/tb/hbf_blk/test_hbf_blk.py::spare_blocks | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/bad_blocks |
| clause/bad_blocks_2529 | test/tb/hbf_blk/test_hbf_blk.py::spare_blocks | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/bad_blocks |
| clause/bad_blocks_5213 | test/tb/hbf_blk/test_hbf_blk.py::spare_blocks | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/bad_blocks |
| clause/bad_blocks_560 | test/tb/hbf_blk/test_hbf_blk.py::spare_blocks | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/bad_blocks |
| clause/bad_blocks_5103 | test/tb/hbf_blk/test_hbf_blk.py::two_lost_pages | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/bad_blocks |

### 기록된 실행 명령

```sh
SEED=1-3 python tb/hbf_blk/run.py blk PL_LG=4
SEED=11-14 CASE=random|resets|settings python tb/hbf_blk/run.py blk PL_LG=4
SEED=4-10 CASE=random|settings_at python tb/hbf_blk/run.py blk PL_LG=4
```

## 관련 배치·배선

[hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md)
