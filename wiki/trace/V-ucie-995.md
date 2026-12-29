# Agree on the same streaming format

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md) · [MA-PROFILE · HBF streaming profile](../microarchitecture/MA-PROFILE.md)

`V-ucie-995` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Both partners must advertise and select Streaming Format 6 before exchanging HBF traffic.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/995)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [IP-ucie-995](IP-ucie-995.md) → V-ucie-995

## Source and evidence

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Integration test · [UCIe adapter and PHY](SS-ADAPTER.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed

## 설계 기록 · Streaming·Format 6 협상

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [ucie/995](IP-ucie-995.md) → V-ucie-995

**검증 기준선 · pass**

지정 시험 전체 통과 · 프로젝트 내부 연동 범위

양단이 Streaming과 Format 6을 협상하고 필수 기능 없는 상대와는 LinkError로 종료해야 한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/ucie_995 | no_answer | pass | [format6](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/format6.json) | ucie/995 |
| clause/ucie_995 | bring_up | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/995 |
| clause/ucie_995 | no_answer | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/995 |
| clause/ucie_995 | no_answer | pass | [stream](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/stream.json) | ucie/995 |

### 기록된 실행 명령

```sh
python ontology/mapping/mapwork/ac/replay.py format6 /tmp/ac-runs
python ontology/mapping/mapwork/ac/replay.py func /tmp/ac-runs
python ontology/mapping/mapwork/ac/replay.py stream /tmp/ac-runs
```

## 관련 배치·배선

[ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)
