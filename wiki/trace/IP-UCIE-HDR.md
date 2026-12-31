# Keep acknowledgements out of the flit type

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md)

`IP-UCIE-HDR` · [Guide](../guide.md) · [Design status](../../index.html)

Test all 255 sequence values with each of three header settings. Updating bits 13 and 12 must leave the flit type unchanged.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-HDR)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → IP-UCIE-HDR → [V-UCIE-HDR](V-UCIE-HDR.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md)

## Source and acceptance

[UCIe 3.0 §3.3.4 · PDF p.80](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.27](../../raw/hbf.pdf#page=27)

Review the [subsystem test](SS-REPLAY.md) and [Test planned](V-UCIE-HDR.md) for this requirement.

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-EVTBND](../../runs/2026-12-31-evtbnd/fpga/board.log) | Component | The receiver matched the reference on 45 ACK-valid cycles, including the response number and kind. | Cover reserved encodings, PID fields and exhaustive header mutations. |

[Compare FPGA runs](../FPGA.md)

## 설계 기록 · 재시도 헤더와 NOP

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → UCIE-HDR → [시험 예정](V-UCIE-HDR.md)

**신규 설계 조건 · 검토 초안**

Retry 사용 시 표 3-5의 Streaming 식별자와 ACK/NAK, 순번, 예약 필드를 구분한다. 플릿 비트 13:12를 바꿔도 유형이 변하지 않아야 한다.

## 근거와 적용 판본

[UCIe §3.3.4 · p.80–84](UCIe-3.md) · [UCIe §3.8 · p.93–94](UCIe-3.md) · [HBF p.27](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[ucie/1014](IP-ucie-1014.md)

검토할 코드 · [rtl/ucie/ucie_adapter_pkg.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter_pkg.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-HDR.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md)
