# Limit the number of unfinished writes

**Micro Architecture Planning** · [MA-WR-COLLECT · Write fragment collection](../microarchitecture/MA-WR-COLLECT.md)

`V-hbf-pending` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Fill the available slots, reject the next page with 0x4 and check that a completed page releases one slot.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/pending)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → [IP-hbf-pending](IP-hbf-pending.md) → V-hbf-pending

## Source and evidence

[hbf_requirements.toml L110](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L110) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61) · [HBF 0.7.0 p.70](../../raw/hbf.pdf#page=70) · [HBF 0.7.0 p.121](../../raw/hbf.pdf#page=121) · [HBF 0.7.0 p.122](../../raw/hbf.pdf#page=122)

Integration test · [Host writes](SS-WRITE.md)

### Physical targets

[hbf_wr_dir](PNR-hbf_wr_dir.md) · Block accepted · review needed<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed

## 설계 기록 · 보류할 수 있는 쓰기 수

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → [SS-WRITE](SS-WRITE.md) → [need/pending](IP-hbf-pending.md) → V-hbf-pending

**검증 기준선 · gap**

근거 부족 1건

설정 한도 직전·도달·초과·해제에서 미완료 페이지 수, 거부 응답 및 슬롯 회수를 확인한다. 허용량 초과 수락은 0건이어야 한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/pending_5158 | test/tb/hbf_csr/test_regs.py::after_reset | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/pending |
| clause/pending_5158 | test/tb/hbf_csr/test_regs.py::every_bit | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/pending |
| clause/pending_2452 | test/tb/hbf_wr/test_hbf_wr.py::limit | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/pending |
| clause/pending_5164 | test/tb/hbf_wr/test_hbf_wr.py::limit | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/pending |
| clause/pending_5167 | test/tb/hbf_wr/test_hbf_wr.py::limit | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/pending |
| clause/pending_5167 | test/tb/hbf_wr/test_hbf_wr.py::limit_edge | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/pending |
| clause/pending_2280 | test/tb/hbf_wr/test_hbf_wr.py::limit_small | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/pending |
| clause/pending_2954 | test/tb/hbf_wr/test_hbf_wr.py::many_commands | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/pending |
| clause/pending_2280 | test/tb/hbf_wr/test_hbf_wr.py::storm_settings | pass | [write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/generated/code/checks/write.xml) | need/pending |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py regs PL_LG=4 MGT=2
SEED=1 python tb/hbf_wr/run.py write
```

## 관련 배치·배선

[hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md)
