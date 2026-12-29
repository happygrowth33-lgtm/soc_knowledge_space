# Restore the original data after scrambling

**Micro Architecture Planning** · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`V-nand-N26` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the order of scrambling and error correction on both write and read paths.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N26)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [IP-nand-N26](IP-nand-N26.md) → V-nand-N26

## Source and evidence

[hbf_read.md L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L66)

Integration test · [NAND device model](SS-MEDIA.md)

### Physical targets

[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed<br>[hbf_rd_core](PNR-hbf_rd_core.md) · Clock tree · review needed

## 설계 기록 · NAND 데이터 스크램블 순서

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-MEDIA](SS-MEDIA.md) → [nand/N26](IP-nand-N26.md) → V-nand-N26

**검증 기준선 · gap**

기준 패턴은 모델에서 확인했다. 실제 저장 경로와 전체 형상 비교가 남았다.

독립 계산한 코드워드와 실경로 저장 비트를 비교하고 판독 원본을 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| nand.contents_and_code | contents_and_code | pass | [nand](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N26 |
| scr.scrambled | scrambled | pass | [scr](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/storage.json) | nand/N26 |

### 기록된 실행 명령

```sh
SEED=1 python tb/hbf_boot/run.py nand PL_LG=6
SEED=1 python tb/hbf_boot/run.py full PL_LG=4 BLK_LG=3 SCR=1
```

## 관련 배치·배선

[hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md)
