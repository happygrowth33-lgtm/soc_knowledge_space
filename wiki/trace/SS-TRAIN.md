# Link training

`SS-TRAIN` · [Guide](../guide.md) · [Design status](../../index.html)

Test successful startup, refusal, timeouts and lane repair through retraining.

SoC requirement · [SOC-10](SOC-10.md)

| Requirement | Review |
| --- | --- |
| [Put every byte back on the right lane](IP-UCIE-LANE.md) | [Test planned](V-UCIE-LANE.md) |
| [Start the sideband before the main link](IP-UCIE-SBINIT.md) | [Test planned](V-UCIE-SBINIT.md) |
| [Agree on the replacement lanes](IP-UCIE-REPAIR.md) | [Test planned](V-UCIE-REPAIR.md) |
| [Agree on signal timing and link speed](IP-UCIE-TRAIN.md) | [Test planned](V-UCIE-TRAIN.md) |
| [Keep traffic safe during recalibration](IP-UCIE-RECAL.md) | [If selected](V-UCIE-RECAL.md) |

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
