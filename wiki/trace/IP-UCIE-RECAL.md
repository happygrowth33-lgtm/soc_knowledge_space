# Keep traffic safe during recalibration

**Micro Architecture Planning** · [MA-PROPOSED-TRAIN · Lane training and repair](../microarchitecture/MA-PROPOSED-TRAIN.md)

`IP-UCIE-RECAL` · [Guide](../guide.md) · [Design status](../../index.html)

Change temperature and voltage during a recalibration request. Check that the link resumes safely or reports a failure without replaying stale data.

**Proposal · If selected** · [Open in the dashboard](../../index.html#draft/UCIE-RECAL)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → IP-UCIE-RECAL → [V-UCIE-RECAL](V-UCIE-RECAL.md)

Physical design · [phy](PNR-phy.md)

## Source and acceptance

[UCIe 3.0 §4.6 · PDF p.173](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.7 · PDF p.168](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.8 · PDF p.171](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-TRAIN.md) and [If selected](V-UCIE-RECAL.md) for this requirement.

## 설계 기록 · 운영 중 재보정과 오류 경로

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → UCIE-RECAL → [조건부](V-UCIE-RECAL.md)

**신규 설계 조건 · 검토 초안**

재보정 기능을 사용할 경우 훈련과 트래픽 정지의 순서를 정의하고 실패 시 재훈련 또는 오류 격리를 수행한다.

## 근거와 적용 판본

[UCIe §4.6 · p.173–174](UCIe-4.md) · [UCIe §4.5.3.7 · p.168–169](UCIe-4.md) · [UCIe §4.5.3.8 · p.171–172](UCIe-4.md)

## 기존 설계와의 관계

[ucie/999](IP-ucie-999.md) · [ucie/971](IP-ucie-971.md)

검토할 코드 · [rtl/ucie/ucie_logphy_ltsm.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_logphy_ltsm.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

FW 관측점 · [NLINK](../fw/registers.md#nlink) · [TEMP](../fw/registers.md#temp)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-RECAL.md) → [phy · external](PNR-phy.md)
