# Link training

`SS-TRAIN` · [Guide](../guide.md) · [Design status](../../index.html)

Test successful startup, refusal, timeouts and lane repair through retraining.

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → SS-TRAIN · [Open this subsystem](../../index.html#arch/SS-TRAIN)

## Sources and test procedure

[HBF 0.7.0 p.28](../../raw/hbf.pdf#page=28) · [UCIe 3.0 §4.5 · PDF p.124](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3 · PDF p.131](https://www.uciexpress.org/3-0-spec-download)

**Test setup** · Delay the partner in sideband initialization and inject faults during lane repair, deskew and speed selection. Retrain after an active transfer.

**Pass criterion** · The two ends agree on the active configuration and lane map. A failed stage cannot enter Active. Timeout and retry outcomes match the selected state transition.

**Save for review** · Training state timeline, lane map at each end, negotiated speed and first recovered transfer

Example · [UCIE-TRAIN](IP-UCIE-TRAIN.md) → [Test planned](V-UCIE-TRAIN.md) → [phy](PNR-phy.md) · External review

## Proposed tests · 5 requirements

1 if selected · 4 planned

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [UCIE-LANE](IP-UCIE-LANE.md) | [UCIe 3.0 §4.1 · PDF p.98](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.1.1 · PDF p.98](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.1.2 · PDF p.100](https://www.uciexpress.org/3-0-spec-download) · [+4 more](IP-UCIE-LANE.md) | Drive each lane separately and in bursts. Compare the recovered bytes and valid signal on both normal and reversed connections. | [Test planned](V-UCIE-LANE.md) | [phy](PNR-phy.md) · External review<br>[package](PNR-package.md) · External review |
| [UCIE-SBINIT](IP-UCIE-SBINIT.md) | [UCIe 3.0 §4.0 · PDF p.98](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.1.5 · PDF p.102](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.1 · PDF p.125](https://www.uciexpress.org/3-0-spec-download) · [+5 more](IP-UCIE-SBINIT.md) | Delay or disconnect a partner during reset and sideband setup. The PHY must recover or report a training error within the allowed time. | [Test planned](V-UCIE-SBINIT.md) | [phy](PNR-phy.md) · External review |
| [UCIE-REPAIR](IP-UCIE-REPAIR.md) | [UCIe 3.0 §4.3 · PDF p.107](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.3.1 · PDF p.107](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.3.2 · PDF p.109](https://www.uciexpress.org/3-0-spec-download) · [+22 more](IP-UCIE-REPAIR.md) | Break data, clock, track and valid wires. Both partners must choose the same replacements and report a fault when they run out of spares. | [Test planned](V-UCIE-REPAIR.md) | [phy](PNR-phy.md) · External review<br>[package](PNR-package.md) · External review |
| [UCIE-TRAIN](IP-UCIE-TRAIN.md) | [UCIe 3.0 §4.4 · PDF p.119](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.4.1 · PDF p.120](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5 · PDF p.124](https://www.uciexpress.org/3-0-spec-download) · [+25 more](IP-UCIE-TRAIN.md) | Exercise every training stage, including voltage, timing, deskew and speed selection. A failed stage must prevent the link from entering Active. | [Test planned](V-UCIE-TRAIN.md) | [phy](PNR-phy.md) · External review |
| [UCIE-RECAL](IP-UCIE-RECAL.md) | [UCIe 3.0 §4.6 · PDF p.173](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.7 · PDF p.168](https://www.uciexpress.org/3-0-spec-download) · [UCIe 3.0 §4.5.3.8 · PDF p.171](https://www.uciexpress.org/3-0-spec-download) | Change temperature and voltage during a recalibration request. Check that the link resumes safely or reports a failure without replaying stale data. | [If selected](V-UCIE-RECAL.md) | [phy](PNR-phy.md) · External review |

## 설계 기록 · 논리 PHY와 훈련

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → SS-TRAIN

초기 기동부터 레인 복구·재훈련까지 정상·거부·시간 초과 경로를 검증한다.

5건 · 시험 예정 4 · 조건부 1

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [UCIE-LANE](IP-UCIE-LANE.md) | 바이트·레인·Valid 정렬 | unassessed | [시험 예정](V-UCIE-LANE.md) | [phy · external](PNR-phy.md) / [package · external](PNR-package.md) |
| [UCIE-SBINIT](IP-UCIE-SBINIT.md) | 측대역 초기화와 기동 실패 | unassessed | [시험 예정](V-UCIE-SBINIT.md) | [phy · external](PNR-phy.md) |
| [UCIE-REPAIR](IP-UCIE-REPAIR.md) | 메인밴드 초기화와 레인 수리 | unassessed | [시험 예정](V-UCIE-REPAIR.md) | [phy · external](PNR-phy.md) / [package · external](PNR-package.md) |
| [UCIE-TRAIN](IP-UCIE-TRAIN.md) | 훈련 시퀀스와 속도 확정 | unassessed | [시험 예정](V-UCIE-TRAIN.md) | [phy · external](PNR-phy.md) |
| [UCIE-RECAL](IP-UCIE-RECAL.md) | 운영 중 재보정과 오류 경로 | unassessed | [조건부](V-UCIE-RECAL.md) | [phy · external](PNR-phy.md) |
