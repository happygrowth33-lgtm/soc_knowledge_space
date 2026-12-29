# Agree on signal timing and link speed

**Micro Architecture Planning** · [MA-PROPOSED-TRAIN · Lane training and repair](../microarchitecture/MA-PROPOSED-TRAIN.md)

`IP-UCIE-TRAIN` · [Guide](../guide.md) · [Design status](../../index.html)

Exercise every training stage, including voltage, timing, deskew and speed selection. A failed stage must prevent the link from entering Active.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-TRAIN)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → IP-UCIE-TRAIN → [V-UCIE-TRAIN](V-UCIE-TRAIN.md)

Physical design · [phy](PNR-phy.md)

## Source and acceptance

[UCIe 3.0 §4.4 · PDF p.119](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.4.1 · PDF p.120](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5 · PDF p.124](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.1.1 · PDF p.125](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.1.2 · PDF p.127](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.1.3 · PDF p.128](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.1.4 · PDF p.129](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4 · PDF p.155](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.1 · PDF p.156](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.2 · PDF p.157](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.3 · PDF p.158](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.4 · PDF p.158](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.5 · PDF p.158](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.6 · PDF p.159](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.7 · PDF p.160](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.8 · PDF p.161](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.9 · PDF p.161](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.10 · PDF p.162](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.11 · PDF p.164](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.12 · PDF p.164](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.4.13 · PDF p.167](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.5 · PDF p.168](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.6 · PDF p.168](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.25 · PDF p.496](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.26 · PDF p.497](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.27 · PDF p.497](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.28 · PDF p.498](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §9.5.3.29 · PDF p.498](https://www.uciexpress.org/3-0-spec-download)

Review the [subsystem test](SS-TRAIN.md) and [Test planned](V-UCIE-TRAIN.md) for this requirement.

## 설계 기록 · 훈련 시퀀스와 속도 확정

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → UCIE-TRAIN → [시험 예정](V-UCIE-TRAIN.md)

**신규 설계 조건 · 검토 초안**

MBTRAIN에서 훈련 패턴, Vref, 타이밍 중심, deskew와 허용 속도를 확인한 뒤 LINKINIT과 ACTIVE로 진행한다.

## 근거와 적용 판본

[UCIe §4.4 · p.119–120](UCIe-4.md) · [UCIe §4.4.1 · p.120–123](UCIe-4.md) · [UCIe §4.5 · p.124–125](UCIe-4.md) · [UCIe §4.5.1.1 · p.125–127](UCIe-4.md) · [UCIe §4.5.1.2 · p.127–128](UCIe-4.md) · [UCIe §4.5.1.3 · p.128–129](UCIe-4.md) · [UCIe §4.5.1.4 · p.129–130](UCIe-4.md) · [UCIe §4.5.3.4 · p.155–156](UCIe-4.md) · [UCIe §4.5.3.4.1 · p.156–157](UCIe-4.md) · [UCIe §4.5.3.4.2 · p.157](UCIe-4.md) · [UCIe §4.5.3.4.3 · p.158](UCIe-4.md) · [UCIe §4.5.3.4.4 · p.158](UCIe-4.md) · [UCIe §4.5.3.4.5 · p.158–159](UCIe-4.md) · [UCIe §4.5.3.4.6 · p.159–160](UCIe-4.md) · [UCIe §4.5.3.4.7 · p.160](UCIe-4.md) · [UCIe §4.5.3.4.8 · p.161](UCIe-4.md) · [UCIe §4.5.3.4.9 · p.161–162](UCIe-4.md) · [UCIe §4.5.3.4.10 · p.162–164](UCIe-4.md) · [UCIe §4.5.3.4.11 · p.164](UCIe-4.md) · [UCIe §4.5.3.4.12 · p.164–167](UCIe-4.md) · [UCIe §4.5.3.4.13 · p.167–168](UCIe-4.md) · [UCIe §4.5.3.5 · p.168](UCIe-4.md) · [UCIe §4.5.3.6 · p.168](UCIe-4.md) · [UCIe §9.5.3.25 · p.496](UCIe-9.md) · [UCIe §9.5.3.26 · p.497](UCIe-9.md) · [UCIe §9.5.3.27 · p.497](UCIe-9.md) · [UCIe §9.5.3.28 · p.498](UCIe-9.md) · [UCIe §9.5.3.29 · p.498](UCIe-9.md)

## 기존 설계와의 관계

[need/phy](IP-hbf-phy.md) · [ucie/1064](IP-ucie-1064.md)

검토할 코드 · [rtl/ucie/ucie_logphy_ltsm.sv](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/ucie/ucie_logphy_ltsm.sv) · 관련 파일의 존재만으로 구현을 인정하지 않는다.

FW 관측점 · [NLINK](../fw/registers.md#nlink)

## 검증과 물리 범위

[시험 방법과 합격 조건](V-UCIE-TRAIN.md) → [phy · external](PNR-phy.md)
