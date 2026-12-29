# Count link errors on the right channel

**Micro Architecture Planning** · [MA-LOG · Channel event capture](../microarchitecture/MA-LOG.md)

`V-hbf-admin_ucie` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Inject flit errors, retries and retraining. Compare the hardware counters with the events observed on each channel.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/admin_ucie)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [IP-hbf-admin_ucie](IP-hbf-admin_ucie.md) → V-hbf-admin_ucie

## Source and evidence

[hbf_requirements.toml L223](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L223) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43)

Integration test · [Device management](SS-MGMT.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed

## 설계 기록 · UCIe 오류 카운터

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [need/admin_ucie](IP-hbf-admin_ucie.md) → V-hbf-admin_ucie

**검증 기준선 · gap**

일부 경로만 확인 · 링크 이벤트와 관리 명령이 있으나 실제 링크 카운터가 끝까지 연결됐는지 입증되지 않았다.

실제 링크에서 발생시킨 플릿·CRC 오류·재전송·재훈련 수와 채널별 관리 명령의 값을 정확히 일치시킨다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/admin_ucie_1486 | test/tb/hbf_csr/test_cmd.py::link_counters | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/admin_ucie |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py cmd PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md) / [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)
