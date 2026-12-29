# Keep direct access locked

**Micro Architecture Planning** · [MA-ACCESS · Access interlocks](../microarchitecture/MA-ACCESS.md) · [MA-TEST · Test port selection](../microarchitecture/MA-TEST.md)

`V-sys-S16` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Set the access lock and check that subsequent requests cannot clear it before the permitted reset.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/sys/S16)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [IP-sys-S16](IP-sys-S16.md) → V-sys-S16

## Source and evidence

[HBF 0.7.0 p.89](../../raw/hbf.pdf#page=89)

Integration test · [Test and access control](SS-TEST.md)

### Physical targets

[missing](PNR-missing.md) · Separate scope

## 설계 기록 · DA 접근 잠금 유지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-TEST](SS-TEST.md) → [sys/S16](IP-sys-S16.md) → V-sys-S16

**검증 기준선 · pass**

지정한 세부 조건 충족 · DFT·현장 진단

등록된 모든 리셋 종류에서 레지스터 읽기와 초기화 결과를 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/mmio_3770 | test/tb/hbf_csr/test_regs.py::things_that_happen | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/mmio |
| clause/mmio_3770 | test/tb/hbf_die/test_review_rst.py::test_review_100mhz | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/mmio |
| clause/mmio_3770 | test/tb/hbf_die/test_review_rst.py::test_review_200mhz | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/mmio |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
python tb/hbf_die/run.py review
```

## 관련 배치·배선

[missing · 별도 판정](PNR-missing.md)
