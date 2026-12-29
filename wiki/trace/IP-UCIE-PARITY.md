# Check optional parity testing under load

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md)

`IP-UCIE-PARITY` · [Guide](../guide.md) · [Design status](../../index.html)

Enable and disable the test, inject a fault and try an unsupported partner. Compare counters and make sure normal traffic stays intact.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/UCIE-PARITY)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → IP-UCIE-PARITY → [V-UCIE-PARITY](V-UCIE-PARITY.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md)

## Source and acceptance

[UCIe 3.0 §3.9 · PDF p.95](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.9 · PDF p.488](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.10 · PDF p.489](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.11 · PDF p.489](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.12 · PDF p.489](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.13 · PDF p.489](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-REPLAY.md) and [If selected](V-UCIE-PARITY.md) for this requirement.

## 설계 기록 · 실시간 패리티 시험

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → UCIE-PARITY → [조건부](V-UCIE-PARITY.md)

**신규 설계 조건 · 검토 초안**

가동 중 패리티 시험을 지원할 경우 양단의 설정 일치와 오류 로그를 확인한다. 미지원 요청은 정상 데이터 흐름을 깨지 않아야 한다.

## 근거와 적용 판본

[UCIe §3.9 · p.95–97](UCIe-3.md) · [UCIe §9.5.3.9 · p.488](UCIe-9.md) · [UCIe §9.5.3.10 · p.489](UCIe-9.md) · [UCIe §9.5.3.11 · p.489](UCIe-9.md) · [UCIe §9.5.3.12 · p.489](UCIe-9.md) · [UCIe §9.5.3.13 · p.489](UCIe-9.md)

## 기존 설계와의 관계

[need/admin_ucie](IP-hbf-admin_ucie.md)

검토할 코드 · [rtl/ucie/ucie_adapter_sb.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter_sb.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

FW 관측점 · [NLINK](../fw/registers.md#nlink)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-PARITY.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md)
