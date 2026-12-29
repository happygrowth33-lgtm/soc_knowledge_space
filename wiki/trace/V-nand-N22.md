# Reject invalid page writes

**Micro Architecture Planning** · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`V-nand-N22` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Detect writes to an unerased page, an out-of-order page or an incomplete page.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N22)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [IP-nand-N22](IP-nand-N22.md) → V-nand-N22

## Source and evidence

[hbf_read.md L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L72)

Integration test · [NAND device model](SS-MEDIA.md)

### Physical targets

[media](PNR-media.md) · Separate scope

## 설계 기록 · 미소거·역순·불완전 페이지 기록 금지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [nand/N22](IP-nand-N22.md) → V-nand-N22

**검증 기준선 · gap**

모델은 위반을 검출한다. 실제 명령 차단의 종단 검증은 남아 있다.

각 위반을 컨트롤러 입구에 주입해 어레이 명령과 데이터의 무변화를 감시한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| misuse.misuse_2 | misuse_2 | pass | [misuse](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N22 |
| misuse.misuse_3 | misuse_3 | pass | [misuse](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N22 |
| misuse.misuse_4 | misuse_4 | pass | [misuse](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N22 |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_boot/run.py misuse PL_LG=6
```

## 관련 배치·배선

[media · 별도 판정](PNR-media.md)
