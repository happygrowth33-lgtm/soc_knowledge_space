# Handle requests to save power

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md)

`IP-UCIE-PM` · [Guide](../guide.md) · [Design status](../../index.html)

The current adapter declines L1 and L2. Verify that the partner receives the refusal and outstanding traffic can continue.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/UCIE-PM)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → IP-UCIE-PM → [V-UCIE-PM](V-UCIE-PM.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md)

## Source and acceptance

[UCIe 3.0 §3.6 · PDF p.90](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.9 · PDF p.172](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.1.7 · PDF p.535](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.2.9 · PDF p.555](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.3.3 · PDF p.566](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.5.3 · PDF p.577](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §10.3.5.4 · PDF p.578](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-REPLAY.md) and [If selected](V-UCIE-PM.md) for this requirement.

## 설계 기록 · L1·L2 진입과 거절

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → UCIE-PM → [조건부](V-UCIE-PM.md)

**신규 설계 조건 · 검토 초안**

지원하지 않는 전력 상태를 광고하지 않는다. 요청에 대한 거절과 정상 Active 복귀, 지원 시 진입·복귀를 각각 확인한다.

## 근거와 적용 판본

[UCIe §3.6 · p.90–91](UCIe-3.md) · [UCIe §4.5.3.9 · p.172](UCIe-4.md) · [UCIe §10.1.7 · p.535–538](UCIe-10.md) · [UCIe §10.2.9 · p.555–558](UCIe-10.md) · [UCIe §10.3.3.3 · p.566](UCIe-10.md) · [UCIe §10.3.5.3 · p.577](UCIe-10.md) · [UCIe §10.3.5.4 · p.578](UCIe-10.md)

## 기존 설계와의 관계

[ucie/999_3](IP-ucie-999_3.md)

검토할 코드 · [rtl/ucie/ucie_adapter_lsm.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter_lsm.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-PM.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md)
