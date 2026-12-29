# Enter or decline a low-power state safely

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md)

`V-ucie-999_3` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Request L1 and L2 under load. Check the response and verify that neither partner loses track of outstanding traffic.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/ucie/999_3)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [IP-ucie-999_3](IP-ucie-999_3.md) → V-ucie-999_3

## Source and evidence

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Integration test · [UCIe adapter and PHY](SS-ADAPTER.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed

## 설계 기록 · 저전력 L1·L2

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [ucie/999_3](IP-ucie-999_3.md) → V-ucie-999_3

**검증 기준선 · gap**

기능 미구현 · 저전력 상태 진입 대신 L1·L2 요청을 거절한다. 거절 시험 통과는 진입과 복귀를 보장하지 않는다.

L1과 L2 각각에 대해 양단 진입·유휴·복귀 후 상태와 데이터가 보존돼야 한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/ucie_999_3 | power_states | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999_3 |

### 기록된 실행 명령

```sh
python ontology/mapping/mapwork/ac/replay.py func /tmp/ac-runs
```

## 관련 배치·배선

[ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)
