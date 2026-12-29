# Rebalance traffic limits after a channel reset

**Micro Architecture Planning** · [MA-THERM · Thermal rate control](../microarchitecture/MA-THERM.md)

`V-sys-S12` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Reset one channel under load and verify the new allowance across the remaining channels.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/sys/S12)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → [IP-sys-S12](IP-sys-S12.md) → V-sys-S12

## Source and evidence

[hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151)

Integration test · [Thermal control](SS-THERM.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_die_aon](PNR-hbf_die_aon.md) · Block accepted

## 설계 기록 · 채널 리셋 후 제한 비율 재균형

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → [sys/S12](IP-sys-S12.md) → V-sys-S12

**검증 기준선 · pass**

지정한 세부 조건 충족 · 열 제어·비상 정지

기준 열 모델에서 리셋 후 50 ms 간격의 여섯 구간을 관찰한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| therm.fair | fair | pass | [therm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | sys/S12 |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_boot/run.py therm
```

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md)
