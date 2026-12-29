# Read and write registers over the sideband

**Micro Architecture Planning** · [MA-ADMIN · Management register file](../microarchitecture/MA-ADMIN.md)

`V-hbf-sideband` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check the channel and address of every request. Return errors and completions in the right order and identify which side owns each mailbox.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/sideband)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [IP-hbf-sideband](IP-hbf-sideband.md) → V-hbf-sideband

## Source and evidence

[hbf_requirements.toml L253](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L253) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.63](../../raw/hbf.pdf#page=63) · [HBF 0.7.0 p.64](../../raw/hbf.pdf#page=64)

Integration test · [Device management](SS-MGMT.md)

### Physical targets

[hbf_sbreg](PNR-hbf_sbreg.md) · Block accepted<br>[hbf_sbreg_host](PNR-hbf_sbreg_host.md) · Block accepted

## 설계 기록 · UCIe 사이드밴드 레지스터 접근

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [need/sideband](IP-hbf-sideband.md) → V-hbf-sideband

**검증 기준선 · gap**

일부 경로만 확인 · 사이드밴드 주소와 응답을 처리한다. 호스트 측 우편함 기능의 책임 범위가 남아 있다.

채널과 주소별 읽기·쓰기, 오류 응답과 응답 순서를 확인한다. 호스트 우편함의 귀속을 확정하고 대상별 시험을 수행한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/sideband_2598 | test/tb/hbf_die/test_parts.py::test_parts_sideband | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/sideband |
| clause/sideband_2619 | test/tb/hbf_die/test_parts.py::test_parts_sideband | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_die_tests.json) | need/sideband |

### 기록된 실행 명령

```sh
python tb/hbf_die/run.py parts
```

## 관련 배치·배선

[hbf_sbreg · accepted](PNR-hbf_sbreg.md) / [hbf_sbreg_host · accepted](PNR-hbf_sbreg_host.md)
