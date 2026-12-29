# Handle a failed metadata write during boot

**Micro Architecture Planning** · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md)

`V-nand-N16` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Isolate the failed block and protect the last usable copy of the mapping.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N16)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → [IP-nand-N16](IP-nand-N16.md) → V-nand-N16

## Source and evidence

[hbf_boot.sv L12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L12)

Integration test · [Boot and recovery](SS-BOOT.md)

### Physical targets

[hbf_boot](PNR-hbf_boot.md) · Block accepted

## 설계 기록 · 부팅 표 기록 실패 블록 격리

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → [nand/N16](IP-nand-N16.md) → V-nand-N16

**검증 기준선 · pass**

지정한 세부 조건 충족 · 기동·메타데이터 복구

각 위치에 실패를 주입하고 로그와 다음 사본의 대상 블록을 검사한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| boot.program_fails | program_fails | pass | [boot](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N16 |

### 기록된 실행 명령

```sh
SEED=1 CASE='first_start|service|warm|foreign|levels|half_a_stop|cattrip_stays|program_fails|reset_beside_a_command' python tb/hbf_boot/run.py boot PL_LG=4 BLK_LG=3 LB_W=3 SPARES=2
```

## 관련 배치·배선

[hbf_boot · accepted](PNR-hbf_boot.md)
