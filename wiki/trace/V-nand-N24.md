# Recover after power fails during a write or erase

**Micro Architecture Planning** · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md) · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`V-nand-N24` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Cut power at several points in the operation. On restart, reject incomplete data and preserve unrelated blocks.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N24)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [IP-nand-N24](IP-nand-N24.md) → V-nand-N24

## Source and evidence

[hbf_die.md L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L76) · [hbf_boot.sv L12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L12)

Integration test · [NAND device model](SS-MEDIA.md)

### Physical targets

[media](PNR-media.md) · Separate scope

## 설계 기록 · 프로그램·소거 도중의 전원 차단 내성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [nand/N24](IP-nand-N24.md) → V-nand-N24

**검증 기준선 · gap**

모델상 전원 차단과 재기록 위반을 확인했다. 소자별 부분 프로그램 특성은 미확인이다.

전압 강하 시점과 복구 속도를 바꾸어 중단 대상과 인접 블록을 재검사한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| full.power_cut | power_cut | pass | [full](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N24 |
| wrong69.misuse_3 | misuse_3 | pass | [wrong69](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N24 |
| wrong69.misuse_4 | misuse_4 | pass | [wrong69](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N24 |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_boot/run.py full PL_LG=4 BLK_LG=3
SEED=1 python tb/hbf_boot/run.py wrong PL_LG=4 BLK_LG=3 NBLK=69
```

## 관련 배치·배선

[media · 별도 판정](PNR-media.md)
