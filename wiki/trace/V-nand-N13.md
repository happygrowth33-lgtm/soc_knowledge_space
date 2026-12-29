# Keep a valid mapping across a warm reset

**Micro Architecture Planning** · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md)

`V-nand-N13` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Reuse the retained table only when it still passes the integrity and configuration checks.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N13)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → [IP-nand-N13](IP-nand-N13.md) → V-nand-N13

## Source and evidence

[hbf_boot.sv L6](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L6) · [hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151)

Integration test · [Boot and recovery](SS-BOOT.md)

### Physical targets

[hbf_boot](PNR-hbf_boot.md) · Block accepted

## 설계 기록 · 웜 리셋의 유효 RAM 표 유지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → [nand/N13](IP-nand-N13.md) → V-nand-N13

**검증 기준선 · pass**

지정한 세부 조건 충족 · 기동·메타데이터 복구

웜 리셋 전후의 복구 표와 run 이전 쓰기 이력을 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| boot.warm | warm | pass | [boot](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N13 |

### 기록된 실행 명령

```sh
SEED=1 CASE='first_start|service|warm|foreign|levels|half_a_stop|cattrip_stays|program_fails|reset_beside_a_command' python tb/hbf_boot/run.py boot PL_LG=4 BLK_LG=3 LB_W=3 SPARES=2
```

## 관련 배치·배선

[hbf_boot · accepted](PNR-hbf_boot.md)
