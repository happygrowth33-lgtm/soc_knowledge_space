# Protect the flit header and both CRCs

**Micro Architecture Planning** · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md)

`V-ucie-1014` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare the header and each half of the flit against the reference encoding. Check the response to injected bit errors.

**Original review note** · The corrected CRC matched the reference on 1,008 single-bit inputs. The result covers the CRC unit. Link interoperability still needs a separate test.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/1014)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [IP-ucie-1014](IP-ucie-1014.md) → V-ucie-1014

## Source and evidence

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Integration test · [UCIe adapter and PHY](SS-ADAPTER.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-EVTBND](../../runs/2026-12-31-evtbnd/fpga/board.log) | Scenario | The hardware compared 2,075 RX outputs on every cycle of eight 64-cycle reference sequences. | Inject each individual payload and header bit and check the standard CRC independently. |
| [K26-RETRY](../../runs/2026-12-29-retry/fpga/board.log) | Component | Checked 765 header combinations and a 126-byte CRC input with 1,008 basis vectors, zeros and a ramp. | Test both flit halves, injected errors, receiver rejection and retry. |

[Compare FPGA runs](../FPGA.md)

## 설계 기록 · 플릿 헤더와 CRC

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [ucie/1014](IP-ucie-1014.md) → V-ucie-1014

**검증 기준선 · pass**

지정 시험 전체 통과 · 프로젝트 내부 연동 범위

두 128 B 구간의 CRC와 헤더를 독립 계산해 비교한다. 정상 입력은 보존되고 각 비트 오류가 검출돼야 한다.

## 후속 관찰

수정한 표준 모드 CRC와 참조 회로의 단위 벡터 1,008개가 일치했다. 링크 전체 적합성은 미판정이다.

[시험 조건 및 한계](../lab.md)

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/ucie_1014 | crc_strength | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/1014 |
| clause/ucie_1014 | every_bit | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/1014 |
| clause/ucie_1014 | reference | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/1014 |

### 기록된 실행 명령

```sh
python ontology/mapping/mapwork/ac/replay.py func /tmp/ac-runs
```

## 관련 배치·배선

[ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)
