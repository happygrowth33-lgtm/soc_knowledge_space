# Keep AXI traffic intact across UCIe

**Micro Architecture Planning** · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md) · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md)

`V-hbf-ucie` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Both ends must agree on the HBF profile, handle backpressure and recover from link errors without losing, duplicating or misrouting data.

**Original review note** · A startup failure blocked the link review. Run the full sequence with both partners, including early requests and recovery.

**Baseline · Blocked** · [Open in the dashboard](../../index.html#req/need/ucie)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [IP-hbf-ucie](IP-hbf-ucie.md) → V-hbf-ucie

## Source and evidence

[hbf_requirements.toml L52](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L52) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.20](../../raw/hbf.pdf#page=20) · [HBF 0.7.0 p.25](../../raw/hbf.pdf#page=25) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27) · [HBF 0.7.0 p.28](../../raw/hbf.pdf#page=28) · [HBF 0.7.0 p.38](../../raw/hbf.pdf#page=38) · [HBF 0.7.0 p.39](../../raw/hbf.pdf#page=39) · [HBF 0.7.0 p.40](../../raw/hbf.pdf#page=40) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78)

Integration test · [UCIe adapter and PHY](SS-ADAPTER.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted

## 29 December engineering test

**Partial** · Both RTL link configurations completed their startup trials, and the integrated channels recovered after reset. The isolated Format 6 checks passed on KV260.

**Still open** · Qualify the HBF profile, silent loss and duplication handling, and interoperability with an independent peer.

[Run evidence](../../runs/2026-12-29-retry/README.md#startup) · [All follow-ups](../retests.md)

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-RETRY](../../runs/2026-12-29-retry/fpga/board.log) | Component | Exercised the Format 6 header builder and CRC function in isolation. | Exercise negotiation, flow control, traffic recovery and a real peer. |

[Compare FPGA runs](../FPGA.md)

## 설계 기록 · AXI 전송과 UCIe CRC·재시도

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [need/ucie](IP-hbf-ucie.md) → V-hbf-ucie

**검증 기준선 · blocked**

finding/own.1 · tb/hbf_die/test_die_link.py::test_link_start in run.py stack / tb/hbf_die/test_die_link.py::test_link_start in run.py npu

기동·협상·흐름 제어·오류 복구 및 HBF Profile을 포함한 모든 링크 조건을 통과해야 한다. 상세 조건은 UCIe 카드에서 확인한다.

[별도 HBF RTL 검토](../lab.md) · open

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/ucie_995 | no_answer | pass | [format6](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/format6.json) | ucie/995 |
| clause/ucie_999_2 | all_errors | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999_2 |
| clause/ucie_1004 | bring_up | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/1004 |
| clause/ucie_995 | bring_up | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/995 |
| clause/ucie_1014 | crc_strength | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/1014 |
| clause/ucie_999_2 | damage_long | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999_2 |
| clause/ucie_999_2 | doubled_flits | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999_2 |
| clause/ucie_1014 | every_bit | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/1014 |
| clause/ucie_1004 | garbled_capabilities | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/1004 |
| clause/ucie_971 | link_error | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/971 |
| clause/ucie_999_2 | lost_flits | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999_2 |
| clause/ucie_1004 | no_answer | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/1004 |
| clause/ucie_995 | no_answer | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/995 |
| clause/ucie_971 | partner_reset | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/971 |
| clause/ucie_999_3 | power_states | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999_3 |
| clause/ucie_1014 | reference | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/1014 |
| clause/ucie_999_2 | repeat_lost | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999_2 |
| clause/ucie_999 | retrain_and_losses | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999 |
| clause/ucie_999 | retrain_any_time | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999 |
| clause/ucie_1004 | sideband_losses | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/1004 |
| clause/ucie_3357 | blocked_channel/stuck=ar_pm | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/3357 |
| clause/ucie_3357 | blocked_channel/stuck=aw_pm | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/3357 |
| clause/ucie_3357 | blocked_channel/stuck=b_pm | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/3357 |
| clause/ucie_3357 | blocked_channel/stuck=r_pm | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/3357 |
| clause/ucie_3357 | blocked_channel/stuck=w_pm | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/3357 |
| clause/ucie_3357 | blocked_port | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/3357 |
| clause/ucie_1314 | equal_low_ids | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/1314 |
| clause/ucie_971 | link_lost/state=0 | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/971 |
| clause/ucie_971 | link_lost/state=10 | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/971 |
| clause/ucie_971 | link_lost/state=12 | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/971 |
| clause/ucie_971 | link_lost/state=9 | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/971 |
| clause/ucie_999_2 | lost_flits | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/999_2 |
| clause/ucie_1314 | page_in_single_writes | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/1314 |
| clause/ucie_1314 | retrain | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/1314 |
| clause/ucie_999 | retrain | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/999 |
| clause/ucie_1314 | same_id_in_order | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/1314 |
| clause/ucie_1064 | starts | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/1064 |
| clause/ucie_995 | no_answer | pass | [stream](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/stream.json) | ucie/995 |

### 기록된 실행 명령

```sh
python ontology/mapping/mapwork/ac/replay.py format6 /tmp/ac-runs
python ontology/mapping/mapwork/ac/replay.py func /tmp/ac-runs
python ontology/mapping/mapwork/ac/replay.py link /tmp/ac-runs
python ontology/mapping/mapwork/ac/replay.py stream /tmp/ac-runs
```

## 관련 배치·배선

[ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md)
