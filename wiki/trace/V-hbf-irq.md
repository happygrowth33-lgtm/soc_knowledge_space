# Notify the host when a channel needs attention

**Micro Architecture Planning** · [MA-LOG · Channel event capture](../microarchitecture/MA-LOG.md)

`V-hbf-irq` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Trigger each interrupt source alone and in combination. Check masking, clearing and events that arrive while firmware services the interrupt.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/irq)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [IP-hbf-irq](IP-hbf-irq.md) → V-hbf-irq

## Source and evidence

[hbf_requirements.toml L259](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L259) · [HBF 0.7.0 p.55](../../raw/hbf.pdf#page=55)

Integration test · [Device management](SS-MGMT.md)

### Physical targets

[hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## 설계 기록 · 호스트 인터럽트

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → [need/irq](IP-hbf-irq.md) → V-hbf-irq

**검증 기준선 · gap**

입력 변경 2건 · 결과 없음 1건

각 이벤트를 단독·동시로 주입하고 마스크 설정과 상태 지우기 전후의 IRQ, 재발생, 해제 시점을 확인한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/irq_2137 | test/tb/hbf_csr/test_log.py::interrupt | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/irq |
| clause/irq_2137_2 | test/tb/hbf_csr/test_log.py::interrupt | pass | [baseline](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/results/hbf_csr_tests.json) | need/irq |

### 기록된 실행 명령

```sh
python tb/hbf_csr/run.py log PL_LG=4 MGT=2
```

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md)
