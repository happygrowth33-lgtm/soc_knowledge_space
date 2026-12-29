# Track flow control per channel

**Micro Architecture Planning** · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md)

`V-ucie-3357` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Exhaust credits on one channel and ensure the others continue to make progress without overspending their own credits.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/3357)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → [IP-ucie-3357](IP-ucie-3357.md) → V-ucie-3357

## Source and evidence

[HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78)

Integration test · [AXI over UCIe](SS-AOU.md)

### Physical targets

[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree

## 설계 기록 · 채널별 흐름 제어

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → [ucie/3357](IP-ucie-3357.md) → V-ucie-3357

**검증 기준선 · pass**

지정 시험 전체 통과 · 프로젝트 내부 연동 범위

AR·R·AW·W·B 각각에 정지를 주어 다른 채널·포트가 진행함을 확인한다. 크레딧 없는 전송은 0건이어야 한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/ucie_3357 | blocked_channel/stuck=ar_pm | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/3357 |
| clause/ucie_3357 | blocked_channel/stuck=aw_pm | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/3357 |
| clause/ucie_3357 | blocked_channel/stuck=b_pm | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/3357 |
| clause/ucie_3357 | blocked_channel/stuck=r_pm | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/3357 |
| clause/ucie_3357 | blocked_channel/stuck=w_pm | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/3357 |
| clause/ucie_3357 | blocked_port | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/3357 |

### 기록된 실행 명령

```sh
python ontology/mapping/mapwork/ac/replay.py link /tmp/ac-runs
```

## 관련 배치·배선

[hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md)
