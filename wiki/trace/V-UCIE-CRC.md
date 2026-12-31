# Check both halves of each flit

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md)

`V-UCIE-CRC` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare both CRCs with the reference circuit using 1,008 single-bit inputs, all zeros and a byte ramp. A bad half must never reach the host as valid data.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-CRC)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → [IP-UCIE-CRC](IP-UCIE-CRC.md) → V-UCIE-CRC

## Source and evidence

[UCIe 3.0 §3.7 · PDF p.92](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.3.4 · PDF p.80](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.5 · PDF p.551](https://www.uciexpress.org/3-0-spec-download)

Integration test · [Link retries](SS-REPLAY.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Not run (previously clock tree) · review needed

## FPGA evidence · KV260

The scenarios below passed on the board. Product acceptance remains separate.

| Board log | Scope | What passed | What remains |
| --- | --- | --- | --- |
| [K26-EVTBND](../../runs/2026-12-31-evtbnd/fpga/board.log) | Component | RX replay matched 64 CRC or framing events across 512 cycles. | Check the independent padding oracle and each CRC bit. |
| [K26-RETRY](../../runs/2026-12-29-retry/fpga/board.log) | Component | Exercised the CRC function on 1,008 basis vectors plus all-zero and ramp patterns. | Validate both receiver halves and reject faulty traffic against an independent implementation. |

[Compare FPGA runs](../FPGA.md)

## 설계 기록 · 두 구간 CRC와 비트 순서

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → [UCIE-CRC](IP-UCIE-CRC.md) → V-UCIE-CRC

**신규 검증 · 시험 예정**

KV260의 기본 CRC 대조와 양단 오류 전파를 나눠 검증한다.

## 시험과 합격 기준

PDF 첨부 참조 회로로 1,008개 기저 벡터·영벡터·0~125 패턴을 양쪽에서 대조하고 CRC 위치별 오류가 데이터로 확정되지 않는지 확인한다.

## 기존 시험을 조사할 출발점

[ucie/1014](V-ucie-1014.md) · [ucie/999_2](V-ucie-999_2.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md)

[상태 해석](../method.md)
