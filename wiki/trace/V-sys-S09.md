# Change the traffic rate at the right temperature

**Micro Architecture Planning** · [MA-THERM · Thermal rate control](../microarchitecture/MA-THERM.md)

`V-sys-S09` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Cross each threshold in both directions and verify the selected thermal state and recovery point.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/sys/S09)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → [IP-sys-S09](IP-sys-S09.md) → V-sys-S09

## Source and evidence

[HBF 0.7.0 p.107](../../raw/hbf.pdf#page=107) · [HBF 0.7.0 p.108](../../raw/hbf.pdf#page=108)

Integration test · [Thermal control](SS-THERM.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted

## 설계 기록 · 온도 경계의 스로틀 상태 전이

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → [sys/S09](IP-sys-S09.md) → V-sys-S09

**검증 기준선 · pass**

지정한 세부 조건 충족 · 열 제어·비상 정지

문턱 근처 왕복 온도, 리셋값 및 런타임 비트 해제의 상태 궤적을 기준 상태기계와 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/heat_3330 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/heat |
| clause/heat_3330 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/heat |
| clause/heat_3330 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/heat |
| clause/heat_3330 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/heat |
| clause/heat_4708 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/heat |
| clause/heat_4708 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/heat |
| clause/heat_4708 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/heat |
| clause/heat_4708 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/heat |
| therm.by_hand | by_hand | pass | [therm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | sys/S09 |
| therm.reset_values | reset_values | pass | [therm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | sys/S09 |
| therm.states | states | pass | [therm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | sys/S09 |

### 기록된 실행 명령

```sh
SEED=1-20 CASE='states|arithmetic' python tb/hbf_boot/run.py therm
SEED=1-20 CASE='states|arithmetic' python tb/hbf_boot/run.py therm NCH=8
python tb/hbf_boot/run.py therm
python tb/hbf_boot/run.py therm NCH=8
SEED=1 python tb/hbf_boot/run.py therm
```

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md)
