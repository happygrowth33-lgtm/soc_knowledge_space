# Wait until both ends are ready

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md) · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md)

`V-ucie-1064` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Hold one partner in startup and send an early request. The link must neither accept it too soon nor leave it waiting forever.

**Original review note** · Startup sequencing blocked the original test. Repeat the early request with both partners and check that the request eventually completes.

**Baseline · Blocked** · [Open in the dashboard](../../index.html#req/ucie/1064)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [IP-ucie-1064](IP-ucie-1064.md) → V-ucie-1064

## Source and evidence

[HBF 0.7.0 p.28](../../raw/hbf.pdf#page=28)

Integration test · [UCIe adapter and PHY](SS-ADAPTER.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted

## 29 December engineering test

**Scenario passed** · Each link configuration completed 1,024 starts with both first-flit orderings. Both also served one pending read exactly once in each of eight delay cases.

**Still open** · The traffic generator respects local readiness. Check independently driven AXI requests and an external interoperable partner separately.

[Run evidence](../../runs/2026-12-29-retry/README.md#startup) · [All follow-ups](../retests.md)

## 설계 기록 · 기동 순서와 조기 요청

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [ucie/1064](IP-ucie-1064.md) → V-ucie-1064

**검증 기준선 · blocked**

finding/own.1 · tb/hbf_die/test_die_link.py::test_link_start in run.py stack / tb/hbf_die/test_die_link.py::test_link_start in run.py npu

양단 기동 순서를 바꾸어 준비 전 전송이 없고 선행 요청이 유실되지 않음을 확인한다. 지정된 재현 시험 전부로 결함을 닫는다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/ucie_1064 | starts | pass | [link](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/link.json) | ucie/1064 |

### 기록된 실행 명령

```sh
python ontology/mapping/mapwork/ac/replay.py link /tmp/ac-runs
```

## 관련 배치·배선

[ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md)
