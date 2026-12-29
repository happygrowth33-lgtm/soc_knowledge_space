# Start the sideband before the main link

**Micro Architecture Planning** · [MA-PROPOSED-TRAIN · Lane training and repair](../microarchitecture/MA-PROPOSED-TRAIN.md)

`IP-UCIE-SBINIT` · [Guide](../guide.md) · [Design status](../../index.html)

Delay or disconnect a partner during reset and sideband setup. The PHY must recover or report a training error within the allowed time.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-SBINIT)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → IP-UCIE-SBINIT → [V-UCIE-SBINIT](V-UCIE-SBINIT.md)

Physical design · [phy](PNR-phy.md)

## Source and acceptance

[UCIe 3.0 §4.0 · PDF p.98](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.1.5 · PDF p.102](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.1 · PDF p.125](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3 · PDF p.131](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.1 · PDF p.132](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.2 · PDF p.133](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.8 · PDF p.171](https://www.uciexpress.org/3-0-spec-download) · [HBF 0.7.0 p.28](../../raw/hbf.pdf#page=28)

Review the [subsystem test](SS-TRAIN.md) and [Test planned](V-UCIE-SBINIT.md) for this requirement.

## 설계 기록 · 측대역 초기화와 기동 실패

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → UCIE-SBINIT → [시험 예정](V-UCIE-SBINIT.md)

**신규 설계 조건 · 검토 초안**

RESET과 SBINIT의 응답·재요청·시간 한도를 확인한 뒤 MBINIT에 진입한다. 실패한 채널은 Ready로 노출하지 않는다.

## 근거와 적용 판본

[UCIe §4.0 · p.98](UCIe-4.md) · [UCIe §4.1.5 · p.102](UCIe-4.md) · [UCIe §4.5.1 · p.125](UCIe-4.md) · [UCIe §4.5.3 · p.131](UCIe-4.md) · [UCIe §4.5.3.1 · p.132](UCIe-4.md) · [UCIe §4.5.3.2 · p.133–136](UCIe-4.md) · [UCIe §4.5.3.8 · p.171–172](UCIe-4.md) · [HBF p.28](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf)

## 기존 설계와의 관계

[ucie/1064](IP-ucie-1064.md) · [need/phy](IP-hbf-phy.md)

검토할 코드 · [rtl/ucie/ucie_logphy_ltsm.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_logphy_ltsm.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

FW 관측점 · [BUCSTS](../fw/registers.md#bucsts)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-SBINIT.md) → [phy · external](PNR-phy.md)
