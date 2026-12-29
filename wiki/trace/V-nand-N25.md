# Reject addresses outside the flash array

**Micro Architecture Planning** · [MA-CORE · NAND geometry adapter](../microarchitecture/MA-CORE.md)

`V-nand-N25` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Exercise the last valid block and the first invalid one. Invalid requests must never reach a real block.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N25)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [IP-nand-N25](IP-nand-N25.md) → V-nand-N25

## Source and evidence

[hbf_die.md L43](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L43) · [hbf_read.md L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L72)

Integration test · [NAND device model](SS-MEDIA.md)

### Physical targets

[media](PNR-media.md) · Separate scope

## 설계 기록 · 존재하지 않는 물리 블록 주소

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [nand/N25](IP-nand-N25.md) → V-nand-N25

**검증 기준선 · gap**

모델에서 100번 초과 검출만 확인했다. 기본 128블록에서는 100번이 정상이다.

NBLK=69에서 68·69·100·127을 구동해 컨트롤러와 모델 양단의 허용·차단을 비교한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| wrong69.misuse_5 | misuse_5 | pass | [wrong69](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N25 |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_boot/run.py wrong PL_LG=4 BLK_LG=3 NBLK=69
```

## 관련 배치·배선

[media · 별도 판정](PNR-media.md)
