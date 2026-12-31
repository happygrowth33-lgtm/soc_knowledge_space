# Protect the flit header and both CRCs

**Micro Architecture Planning** · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md)

`IP-ucie-1014` · [Guide](../guide.md) · [Design status](../../index.html)

Compare the header and each half of the flit against the reference encoding. Check the response to injected bit errors.

**Original review note** · The corrected CRC matched the reference on 1,008 single-bit inputs. The result covers the CRC unit. Link interoperability still needs a separate test.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/1014)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → IP-ucie-1014 → [V-ucie-1014](V-ucie-1014.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md)

## Source and acceptance

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Review the [subsystem test](SS-ADAPTER.md) and [Passed](V-ucie-1014.md) for this requirement.

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-EVTBND](../../runs/2026-12-31-evtbnd/fpga/board.log) | Scenario | The hardware compared 2,075 RX outputs on every cycle of eight 64-cycle reference sequences. | Inject each individual payload and header bit and check the standard CRC independently. |
| [K26-RETRY](../../runs/2026-12-29-retry/fpga/board.log) | Component | Checked 765 header combinations and a 126-byte CRC input with 1,008 basis vectors, zeros and a ramp. | Test both flit halves, injected errors, receiver rejection and retry. |

[Compare FPGA runs](../FPGA.md)

## 설계 기록 · 플릿 헤더와 CRC

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → `ucie/1014` → [검증 pass](V-ucie-1014.md)

## 판정할 조건

두 128 B 구간의 CRC와 헤더를 독립 계산해 비교한다. 정상 입력은 보존되고 각 비트 오류가 검출돼야 한다.

## 출처

HBF v0.7 · L1014

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 26

## 관련 설계 노트

- [Format 6 헤더·CRC와 무표시 유실 재현](../link.md) · UCIE p. 80, 82, 92, 93

- [검증 기록과 FPGA 적용 범위](../lab.md)

## 구현 기준선

`full` · 전송 플릿을 두 CRC 구간으로 나누고 수신 측에서 각각 검사한다.

- [rtl/ucie/ucie_adapter_rx.sv L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_rx.sv#L76)
- [rtl/ucie/ucie_adapter_tx.sv L205](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_tx.sv#L205)

## 추적

[시험·증거·보류 사유](V-ucie-1014.md) → [ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)

**후속 관찰**

수정한 표준 모드 CRC와 참조 회로의 단위 벡터 1,008개가 일치했다. 링크 전체 적합성은 미판정이다.

## 관련 신규 조건

[UCIE-FORMAT](IP-UCIE-FORMAT.md) · [UCIE-HDR](IP-UCIE-HDR.md) · [UCIE-CRC](IP-UCIE-CRC.md) · [UCIE-VENDOR](IP-UCIE-VENDOR.md) · [UCIE-LANE](IP-UCIE-LANE.md) · [UCIE-GOLD](IP-UCIE-GOLD.md)
