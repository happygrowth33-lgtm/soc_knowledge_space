# Keep factory-marked bad blocks out of service

**Micro Architecture Planning** · [MA-BLOCK · Bad-block retirement](../microarchitecture/MA-BLOCK.md) · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md)

`V-nand-N23` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Mark a block as defective before startup and check that normal requests never select it.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N23)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [IP-nand-N23](IP-nand-N23.md) → V-nand-N23

## Source and evidence

[hbf_die.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L77) · [hbf_die.md L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L78)

Integration test · [NAND device model](SS-MEDIA.md)

### Physical targets

[media](PNR-media.md) · Separate scope

## 설계 기록 · 공장 불량 블록 접근 차단

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [nand/N23](IP-nand-N23.md) → V-nand-N23

**검증 기준선 · pass**

지정한 세부 조건 충족 · 셀 동작·매체 계약

공장 마크를 주입한 뒤 초기 표와 이후 할당 및 명령 이력을 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/bad_blocks_560_2 | test/tb/hbf_blk/test_hbf_blk.py::jobs | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_blk_tests.json) | need/bad_blocks |
| boot.first_start | first_start | pass | [boot](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N23 |

### 기록된 실행 명령

```sh
SEED=1-3 python tb/hbf_blk/run.py blk PL_LG=4
SEED=1 CASE='first_start|service|warm|foreign|levels|half_a_stop|cattrip_stays|program_fails|reset_beside_a_command' python tb/hbf_boot/run.py boot PL_LG=4 BLK_LG=3 LB_W=3 SPARES=2
```

## 관련 배치·배선

[media · 별도 판정](PNR-media.md)
