# Return AXI responses to the right requester

**Micro Architecture Planning** · [MA-ID · Transaction identity](../microarchitecture/MA-ID.md) · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md)

`V-ucie-1314` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Mix ports, IDs and traffic directions while stalling the receiver. Every response must return to the port that issued the request.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/1314)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → [IP-ucie-1314](IP-ucie-1314.md) → V-ucie-1314

## Source and evidence

[HBF 0.7.0 p.39](../../raw/hbf.pdf#page=39)

Integration test · [AXI over UCIe](SS-AOU.md)

### Physical targets

[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree

## 설계 기록 · AXI 응답 귀속

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → [ucie/1314](IP-ucie-1314.md) → V-ucie-1314

**검증 기준선 · pass**

지정 시험 전체 통과 · 프로젝트 내부 연동 범위

읽기와 쓰기 모두에서 ID, USER, 상태 및 마지막 beat를 송수신 대조한다. 같은 하위 ID의 동시 요청과 오류 응답을 포함한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/ucie_1314 | equal_low_ids | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/1314 |
| clause/ucie_1314 | page_in_single_writes | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/1314 |
| clause/ucie_1314 | retrain | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/1314 |
| clause/ucie_1314 | same_id_in_order | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/1314 |

### 기록된 실행 명령

```sh
python ontology/mapping/mapwork/ac/replay.py link /tmp/ac-runs
```

## 관련 배치·배선

[hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md)
