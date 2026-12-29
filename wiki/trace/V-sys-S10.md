# Keep the critical alarm active until it is safe to clear

**Micro Architecture Planning** · [MA-THERM · Thermal rate control](../microarchitecture/MA-THERM.md)

`V-sys-S10` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Trip the alarm at each sensor and check the latch and release behavior around reset.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/sys/S10)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → [IP-sys-S10](IP-sys-S10.md) → V-sys-S10

## Source and evidence

[hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151) · [HBF 0.7.0 p.107](../../raw/hbf.pdf#page=107)

Integration test · [Thermal control](SS-THERM.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted

## 설계 기록 · 과열 경보 유지와 해제

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → [sys/S10](IP-sys-S10.md) → V-sys-S10

**검증 기준선 · pass**

지정한 세부 조건 충족 · 열 제어·비상 정지

짧은 펄스와 다양한 리셋 전후에 CES의 유지 및 명시적 해제를 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/mmio_3137 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| clause/mmio_3137 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| clause/mmio_3137 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| clause/mmio_3137 | test/tb/hbf_boot/test_hbf_therm.py::states | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_boot_tests.json) | need/mmio |
| boot.cattrip_stays | cattrip_stays | pass | [boot](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | sys/S10 |
| therm.by_hand | by_hand | pass | [therm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | sys/S10 |

### 기록된 실행 명령

```sh
SEED=1-20 CASE='states|arithmetic' python tb/hbf_boot/run.py therm
SEED=1-20 CASE='states|arithmetic' python tb/hbf_boot/run.py therm NCH=8
python tb/hbf_boot/run.py therm
python tb/hbf_boot/run.py therm NCH=8
SEED=1 CASE='first_start|service|warm|foreign|levels|half_a_stop|cattrip_stays|program_fails|reset_beside_a_command' python tb/hbf_boot/run.py boot PL_LG=4 BLK_LG=3 LB_W=3 SPARES=2
SEED=1 python tb/hbf_boot/run.py therm
```

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md)
