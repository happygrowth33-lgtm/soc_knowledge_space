# Replay damaged traffic in order

**Micro Architecture Planning** · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md)

`V-ucie-999_2` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Drop, repeat and corrupt flits. Compare the delivered data with the original stream and flag every missing or duplicated transfer.

**Original review note** · A later test found a problem. With no error signal from the partner, plain mode delivered bad data in all 20 drop trials and all 20 duplicate trials.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/999_2)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [IP-ucie-999_2](IP-ucie-999_2.md) → V-ucie-999_2

## Source and evidence

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Integration test · [UCIe adapter and PHY](SS-ADAPTER.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-EVTBND](../../runs/2026-12-31-evtbnd/fpga/board.log) | Component | The event-window RTL reported 21 sequence errors and 156 accepted payloads. All eight deliberate comparison errors were detected. | Prove ordering across repeated losses and ACK drops with a sender and a complete link. |

[Compare FPGA runs](../FPGA.md)

## 설계 기록 · 플릿 재전송과 순서 보존

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [ucie/999_2](IP-ucie-999_2.md) → V-ucie-999_2

**검증 기준선 · pass**

지정 시험 전체 통과 · 프로젝트 내부 연동 범위

손상·유실·중복 플릿, ACK 유실과 연속 오류를 주입한다. 정상 데이터가 순서대로 한 번씩 전달되어야 한다.

## 후속 관찰

경고 · 상대의 오류 표시가 없는 일반 모드에서 유실과 중복이 각각 20/20회 잘못된 데이터로 전달됐다. 내부 확장 모드와 분리해 검토한다.

[시험 조건 및 한계](../lab.md)

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/ucie_999_2 | all_errors | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999_2 |
| clause/ucie_999_2 | damage_long | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999_2 |
| clause/ucie_999_2 | doubled_flits | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999_2 |
| clause/ucie_999_2 | lost_flits | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999_2 |
| clause/ucie_999_2 | repeat_lost | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/999_2 |
| clause/ucie_999_2 | lost_flits | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/999_2 |

### 기록된 실행 명령

```sh
python ontology/mapping/mapwork/ac/replay.py func /tmp/ac-runs
python ontology/mapping/mapwork/ac/replay.py link /tmp/ac-runs
```

## 관련 배치·배선

[ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)
