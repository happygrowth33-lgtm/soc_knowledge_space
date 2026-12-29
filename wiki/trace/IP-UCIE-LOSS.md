# Catch a missing or duplicated flit

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md)

`IP-UCIE-LOSS` · [Guide](../guide.md) · [Design status](../../index.html)

Drop or duplicate a complete flit without a PHY warning. The earlier test delivered incorrect data in all 20 trials of each fault. Define how both ends detect and report it.

**Original review note** · With no error signal from the partner, plain mode delivered bad data in all 20 drop trials and all 20 duplicate trials.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-LOSS)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → IP-UCIE-LOSS → [V-UCIE-LOSS](V-UCIE-LOSS.md)

Physical design · [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · [phy](PNR-phy.md)

## Source and acceptance

[UCIe 3.0 §3.8 · PDF p.93](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.10 · PDF p.250](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Review the [subsystem test](SS-REPLAY.md) and [Blocked](V-UCIE-LOSS.md) for this requirement.

## 설계 기록 · 무표시 유실·중복의 처리 계약

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → [SOC-09](SOC-09.md) → [SS-REPLAY](SS-REPLAY.md) → UCIE-LOSS → [차단](V-UCIE-LOSS.md)

**신규 설계 조건 · 검토 초안**

PHY 오류 표시가 없는 전체 플릿 유실·중복을 주입할 때 잘못된 데이터를 정상 완료하지 않는다. 보장 경계와 누락 감지 주체를 명시한다.

## 근거와 적용 판본

[UCIe §3.8 · p.93–94](UCIe-3.md) · [UCIe §5.10 · p.250–251](UCIe-5.md) · [HBF p.26](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[ucie/999_2](IP-ucie-999_2.md)

검토할 코드 · [rtl/ucie/ucie_adapter_rx.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_adapter_rx.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

FW 관측점 · [NERR](../fw/registers.md#nerr) · [NLINK](../fw/registers.md#nlink)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-LOSS.md) → [ucie_adapter_wrap · not_run](PNR-ucie_adapter_wrap.md) / [phy · external](PNR-phy.md)
