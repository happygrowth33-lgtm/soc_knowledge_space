# Shut down safely if cooling fails

**Micro Architecture Planning** · [MA-TRIP · Emergency power shutdown](../microarchitecture/MA-TRIP.md)

`V-sys-S13` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Remove cooling under load and record the order of throttling, alarms and shutdown.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S13)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → [IP-sys-S13](IP-sys-S13.md) → V-sys-S13

## Source and evidence

[HBF 0.7.0 p.107](../../raw/hbf.pdf#page=107)

Integration test · [Thermal control](SS-THERM.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[package](PNR-package.md) · Separate scope

## 설계 기록 · 냉각 상실 시 패키지 안전 종료

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → [sys/S13](IP-sys-S13.md) → V-sys-S13

**검증 기준선 · gap**

열 제어기 단독의 폐루프 결과만 있다. 호스트와 실제 적층까지 연결해야 한다.

냉각 중단 중 다이별 온도·CATTRIP·기록 완료·링크 오류·종료 순서를 함께 측정한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| therm.closed_loop | closed_loop | pass | [therm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | sys/S13 |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_boot/run.py therm
```

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md) / [package · 별도 판정](PNR-package.md)
