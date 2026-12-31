# Check both halves of each flit

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md)

`IP-UCIE-CRC` · [Guide](../guide.md) · [Design status](../../index.html)

Compare both CRCs with the reference circuit using 1,008 single-bit inputs, all zeros and a byte ramp. A bad half must never reach the host as valid data.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-CRC)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → IP-UCIE-CRC → [V-UCIE-CRC](V-UCIE-CRC.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md)

## Source and acceptance

[UCIe 3.0 §3.7 · PDF p.92](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.3.4 · PDF p.80](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.5 · PDF p.551](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-REPLAY.md) and [Test planned](V-UCIE-CRC.md) for this requirement.

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-EVTBND](../../runs/2026-12-31-evtbnd/fpga/board.log) | Component | RX replay matched 64 CRC or framing events across 512 cycles. | Check the independent padding oracle and each CRC bit. |
| [K26-RETRY](../../runs/2026-12-29-retry/fpga/board.log) | Component | Exercised the CRC function on 1,008 basis vectors plus all-zero and ramp patterns. | Validate both receiver halves and reject faulty traffic against an independent implementation. |

[Compare FPGA runs](../FPGA.md)

## 설계 기록 · 두 구간 CRC와 비트 순서

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → UCIE-CRC → [시험 예정](V-UCIE-CRC.md)

**신규 설계 조건 · 검토 초안**

표준 경로는 각 구간의 126 B와 규격 패딩을 독립 계산한다. 프로젝트 전용 순번 패딩을 기본 경로에 사용하지 않는다.

## 근거와 적용 판본

[UCIe §3.7 · p.92](UCIe-3.md) · [UCIe §3.3.4 · p.80–84](UCIe-3.md) · [UCIe §10.2.5 · p.551–552](UCIe-10.md)

## 기존 설계와의 관계

[ucie/1014](IP-ucie-1014.md) · [ucie/999_2](IP-ucie-999_2.md)

검토할 코드 · [rtl/ucie/ucie_adapter_pkg.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter_pkg.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-CRC.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md)
