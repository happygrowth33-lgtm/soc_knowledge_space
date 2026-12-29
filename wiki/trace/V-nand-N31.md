# Warn when a read needs substantial correction

**Micro Architecture Planning** · [MA-READ-ECC · Tagged ECC pipeline](../microarchitecture/MA-READ-ECC.md)

`V-nand-N31` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Return valid corrected data and raise the configured warning when the correction threshold is reached.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N31)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → [IP-nand-N31](IP-nand-N31.md) → V-nand-N31

## Source and evidence

[hbf_read.md L36](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L36)

Integration test · [Error correction and retry](SS-ECC.md)

### Physical targets

[hbf_ecc_dec](PNR-hbf_ecc_dec.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed

## 설계 기록 · 고정정 워드 경고와 데이터 유효성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-ECC](SS-ECC.md) → [nand/N31](IP-nand-N31.md) → V-nand-N31

**검증 기준선 · pass**

지정한 세부 조건 충족 · 오류 정정·재시도

경고 문턱 근처 오류를 주입해 데이터와 경고 상태를 한 쌍으로 비교한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/ecc_2352 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/ecc |
| clause/ecc_2352 | test/tb/hbf/test_hbf_read.py::codes | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_read_tests.json) | need/ecc |

### 기록된 실행 명령

```sh
DEC=sw python tb/hbf/run.py read PL_LG=4
python tb/hbf/run.py read PL_LG=7
```

## 관련 배치·배선

[hbf_ecc_dec · accepted](PNR-hbf_ecc_dec.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md)
