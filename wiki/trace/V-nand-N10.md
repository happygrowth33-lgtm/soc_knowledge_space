# Start each NAND die in the right order

**Micro Architecture Planning** · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md)

`V-nand-N10` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the reset and initialization sequence for every die before the first data access.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N10)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → [IP-nand-N10](IP-nand-N10.md) → V-nand-N10

## Source and evidence

[hbf_die.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L77) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Integration test · [Boot and recovery](SS-BOOT.md)

### Physical targets

[hbf_boot](PNR-hbf_boot.md) · Block accepted

## 설계 기록 · NAND 전원 인가 초기화

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → [nand/N10](IP-nand-N10.md) → V-nand-N10

**검증 기준선 · pass**

지정한 세부 조건 충족 · 기동·메타데이터 복구

초기 매체와 명령 대기 중 재기동을 각각 실행해 초기화 순서와 run 도달을 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| boot.first_start | first_start | pass | [boot](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N10 |
| boot.reset_beside_a_command | reset_beside_a_command | pass | [boot](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N10 |

### 기록된 실행 명령

```sh
SEED=1 CASE='first_start|service|warm|foreign|levels|half_a_stop|cattrip_stays|program_fails|reset_beside_a_command' python tb/hbf_boot/run.py boot PL_LG=4 BLK_LG=3 LB_W=3 SPARES=2
```

## 관련 배치·배선

[hbf_boot · accepted](PNR-hbf_boot.md)
