# Handle a missing or stale temperature reading

**Micro Architecture Planning** · [MA-THERM · Thermal rate control](../microarchitecture/MA-THERM.md) · [MA-TRIP · Emergency power shutdown](../microarchitecture/MA-TRIP.md)

`V-sys-S14` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Stop a sensor or delay its updates and verify that the controller enters the specified safe state.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S14)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → [IP-sys-S14](IP-sys-S14.md) → V-sys-S14

## Source and evidence

[HBF 0.7.0 p.21](../../raw/hbf.pdf#page=21)

Integration test · [Thermal control](SS-THERM.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[package](PNR-package.md) · Separate scope

## 설계 기록 · 센서 고장과 갱신 지연 대응

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → [sys/S14](IP-sys-S14.md) → V-sys-S14

**검증 기준선 · gap**

샘플링 지연 관찰만 있다. 독립적인 센서 고장 진단이 필요하다.

센서 고정값, 읽기 누락 및 주기 지연을 주입해 안전 시간 예산과 경보를 검증한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| therm.slow_sensor | slow_sensor | pass | [therm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | sys/S14 |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_boot/run.py therm
```

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md) / [package · 별도 판정](PNR-package.md)
