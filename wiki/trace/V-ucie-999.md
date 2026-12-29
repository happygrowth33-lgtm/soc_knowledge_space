# Keep a session intact during retraining

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md)

`V-ucie-999` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Start retraining with traffic in flight. Check that each outstanding transaction completes once or reports an explicit failure.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/999)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [IP-ucie-999](IP-ucie-999.md) → V-ucie-999

## Source and evidence

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Integration test · [UCIe adapter and PHY](SS-ADAPTER.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed

## 설계 기록 · 재훈련 중 세션 유지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [ucie/999](IP-ucie-999.md) → V-ucie-999

**검증 기준선 · pass**

지정 시험 전체 통과 · 프로젝트 내부 연동 범위

전송 중 재훈련을 주입해 세션을 유지하고 수락한 모든 명령을 유실·중복 없이 완료한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/ucie_999 | retrain_and_losses | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999 |
| clause/ucie_999 | retrain_any_time | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999 |
| clause/ucie_999 | retrain | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/999 |

### 기록된 실행 명령

```sh
python ontology/mapping/mapwork/ac/replay.py func /tmp/ac-runs
python ontology/mapping/mapwork/ac/replay.py link /tmp/ac-runs
```

## 관련 배치·배선

[ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)
