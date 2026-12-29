# Replay each flit once, even at rollover

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md)

`IP-UCIE-REPLAY` · [Guide](../guide.md) · [Design status](../../index.html)

Exercise 254 → 255 → 1, late acknowledgements and a full retry buffer. The sender must keep every unacknowledged flit until it is safe to reuse its slot.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-REPLAY)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → IP-UCIE-REPLAY → [V-UCIE-REPLAY](V-UCIE-REPLAY.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md)

## Source and acceptance

[UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §3.5 · PDF p.89](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-REPLAY.md) and [Test planned](V-UCIE-REPLAY.md) for this requirement.

## 설계 기록 · ACK·NAK와 순번 순환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → UCIE-REPLAY → [시험 예정](V-UCIE-REPLAY.md)

**신규 설계 조건 · 검토 초안**

프로젝트의 순번 1~255와 미확인 최대 127개 경계에서 재전송 데이터를 유지한다. 선택적 NAK를 사용하지 않는다.

## 근거와 적용 판본

[UCIe §3.8 · p.93–94](UCIe-3.md) · [UCIe §3.5 · p.89–90](UCIe-3.md)

## 기존 설계와의 관계

[ucie/999_2](IP-ucie-999_2.md)

검토할 코드 · [rtl/ucie/ucie_adapter_tx.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter_tx.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-REPLAY.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md)
