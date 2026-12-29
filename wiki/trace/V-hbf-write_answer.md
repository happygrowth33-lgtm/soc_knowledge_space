# Acknowledge a write only when it finishes

**Micro Architecture Planning** · [MA-COHERENCE · Read-after-write ordering](../microarchitecture/MA-COHERENCE.md) · [MA-WR-RESP · Write completion and recovery](../microarchitecture/MA-WR-RESP.md)

`V-hbf-write_answer` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Send one AXI write response after the data is stored or a final error is known. Check stalls and repeated IDs.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/write_answer)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → [IP-hbf-write_answer](IP-hbf-write_answer.md) → V-hbf-write_answer

## Source and evidence

[hbf_requirements.toml L128](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L128) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61) · [HBF 0.7.0 p.62](../../raw/hbf.pdf#page=62)

Integration test · [Host writes](SS-WRITE.md)

### Physical targets

[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed

## 설계 기록 · 플래시 저장 후 쓰기 응답

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → [need/write_answer](IP-hbf-write_answer.md) → V-hbf-write_answer

**검증 기준선 · gap**

결과 없음 4건

요청마다 저장 완료 또는 확정 오류 뒤에 B 응답을 정확히 한 번 내보낸다. 정지와 ID 재사용에서도 조기·중복·누락 응답은 허용하지 않는다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/write_answer_612 | test/tb/hbf_csr/test_route.py::nobody_takes_the_answers | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/write_answer |
| clause/write_answer_2537 | test/tb/hbf_csr/test_route.py::severe | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/write_answer |
| clause/write_answer_2437 | test/tb/hbf_wr/test_hbf_wr.py::fields | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_answer |
| clause/write_answer_2447 | test/tb/hbf_wr/test_hbf_wr.py::fields | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_answer |
| clause/write_answer_1461 | test/tb/hbf_wr/test_hbf_wr.py::one_id | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_answer |
| clause/write_answer_2447 | test/tb/hbf_wr/test_hbf_wr.py::one_id | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_answer |
| clause/write_answer_2269 | test/tb/hbf_wr/test_hbf_wr.py::program_fails | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_answer |
| clause/write_answer_1461 | test/tb/hbf_wr/test_hbf_wr.py::same_id | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/write_answer |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py route PL_LG=4 MGT=2
SEED=1 python tb/hbf_wr/run.py write
```

## 관련 배치·배선

[hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md)
