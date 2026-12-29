# Recover when either end of the link disconnects

**Micro Architecture Planning** · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md) · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md)

`V-ucie-971` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Drop each end in turn. Both partners must report the disconnect and resume without accepting stale data.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/971)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [IP-ucie-971](IP-ucie-971.md) → V-ucie-971

## Source and evidence

[HBF 0.7.0 p.25](../../raw/hbf.pdf#page=25)

Integration test · [UCIe adapter and PHY](SS-ADAPTER.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted

## 설계 기록 · 양단 단절 보고와 복구

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [ucie/971](IP-ucie-971.md) → V-ucie-971

**검증 기준선 · pass**

지정 시험 전체 통과 · 프로젝트 내부 연동 범위

링크 강제 단절 시 양쪽에 오류가 유지되고 리셋 후 이전 세션의 데이터·응답 없이 복귀해야 한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/ucie_971 | link_error | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/971 |
| clause/ucie_971 | partner_reset | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/971 |
| clause/ucie_971 | link_lost/state=0 | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/971 |
| clause/ucie_971 | link_lost/state=10 | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/971 |
| clause/ucie_971 | link_lost/state=12 | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/971 |
| clause/ucie_971 | link_lost/state=9 | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/971 |

### 기록된 실행 명령

```sh
python ontology/mapping/mapwork/ac/replay.py func /tmp/ac-runs
python ontology/mapping/mapwork/ac/replay.py link /tmp/ac-runs
```

## 관련 배치·배선

[ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md)
