# Keep the first and last transfers intact

**Micro Architecture Planning** · [MA-PROPOSED-SI · Physical lane margins](../microarchitecture/MA-PROPOSED-SI.md)

`IP-UCIE-CLOCK` · [Guide](../guide.md) · [Design status](../../index.html)

Check skew, supply noise and clock gating at the electrical limits. Compare data and valid signals as the link enters and leaves idle.

**Original review note** · We need power and clock models plus measurements on the target package.

**Proposal · Blocked** · [Open in the dashboard](../../index.html#draft/UCIE-CLOCK)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → IP-UCIE-CLOCK → [V-UCIE-CLOCK](V-UCIE-CLOCK.md)

Physical design · [phy](PNR-phy.md) · [package](PNR-package.md)

## Source and acceptance

[UCIe 3.0 §4.1.3 · PDF p.101](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.1.4 · PDF p.101](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.1.2 · PDF p.185](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.5 · PDF p.201](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.5.1 · PDF p.202](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.6 · PDF p.205](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.11 · PDF p.251](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §5.12 · PDF p.253](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-SI.md) and [Blocked](V-UCIE-CLOCK.md) for this requirement.

## 설계 기록 · 클록·전원·유휴 상태

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-SI](SS-SI.md) → UCIE-CLOCK → [차단](V-UCIE-CLOCK.md)

**신규 설계 조건 · 검토 초안**

허용 클록 모드별 게이팅과 재가동, 스큐·전원 잡음·Electrical Idle 전이를 점검한다.

## 근거와 적용 판본

[UCIe §4.1.3 · p.101](UCIe-4.md) · [UCIe §4.1.4 · p.101](UCIe-4.md) · [UCIe §5.1.2 · p.185–186](UCIe-5.md) · [UCIe §5.5 · p.201–202](UCIe-5.md) · [UCIe §5.5.1 · p.202–204](UCIe-5.md) · [UCIe §5.6 · p.205](UCIe-5.md) · [UCIe §5.11 · p.251–253](UCIe-5.md) · [UCIe §5.12 · p.253](UCIe-5.md)

## 기존 설계와의 관계

[need/phy](IP-hbf-phy.md) · [need/power_up](IP-hbf-power_up.md)

검토할 코드 · [rtl/ucie/ucie_logphy.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_logphy.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-CLOCK.md) → [phy · external](PNR-phy.md) / [package · external](PNR-package.md)
