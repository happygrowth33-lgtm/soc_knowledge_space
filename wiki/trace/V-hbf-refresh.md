# Refresh data before it becomes unreliable

**Micro Architecture Planning** · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`V-hbf-refresh` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Trigger a rewrite at the read or retention limit. Verify data, counters and concurrent reads while the mapping changes.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/refresh)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [IP-hbf-refresh](IP-hbf-refresh.md) → V-hbf-refresh

## Source and evidence

[hbf_requirements.toml L178](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L178) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118)

Integration test · [Block management](SS-FTL.md)

### Physical targets

[hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed

## 설계 기록 · 보존을 위한 데이터 재기록

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-FTL](SS-FTL.md) → [need/refresh](IP-hbf-refresh.md) → V-hbf-refresh

**검증 기준선 · gap**

근거 부족 2건 · 입력 변경 1건 · 시험 없음 1건

읽기 한도 또는 보존 시간에 따른 재기록 요청을 주입한다. 재기록 후 유효 데이터, 오류 보고, 카운터와 동시 읽기 결과를 대조한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/refresh_5004 | test/tb/hbf_blk/test_hbf_blk.py::counters | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/refresh |

### 기록된 실행 명령

```sh
SEED=1-3 python tb/hbf_blk/run.py blk PL_LG=4
```

## 관련 배치·배선

[hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)
