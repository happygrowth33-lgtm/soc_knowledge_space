# Keep essential registers available during power changes

`V-hbf-always_on` · [Guide](../guide.md) · [Design status](../../index.html)

Read the always-on registers before and after power transitions. Check which values reset and which must survive.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/always_on)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [IP-hbf-always_on](IP-hbf-always_on.md) → V-hbf-always_on

Physical design · [hbf_die_aon](PNR-hbf_die_aon.md)

## 설계 기록 · 상시 전원 레지스터

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-POWER](SS-POWER.md) → [need/always_on](IP-hbf-always_on.md) → V-hbf-always_on

**검증 기준선 · gap**

입력 변경 8건

주 전원 전환 및 리셋 전후에 상시 전원 레지스터의 가용성, 전압 포인터와 유지·초기화 값을 비교한다.

[별도 HBF RTL 검토](../lab.md) · older

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/always_on_2926 | test/tb/hbf_csr/test_regs.py::always_on | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/always_on |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_die_aon · accepted](PNR-hbf_die_aon.md)
