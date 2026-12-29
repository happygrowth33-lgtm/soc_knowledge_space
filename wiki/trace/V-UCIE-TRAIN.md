# Agree on signal timing and link speed

`V-UCIE-TRAIN` · [Guide](../guide.md) · [Design status](../../index.html)

Exercise every training stage, including voltage, timing, deskew and speed selection. A failed stage must prevent the link from entering Active.

**Proposal · Test planned** · [Open in the dashboard](../../index.html#draft/UCIE-TRAIN)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → [IP-UCIE-TRAIN](IP-UCIE-TRAIN.md) → V-UCIE-TRAIN

Physical design · [phy](PNR-phy.md)

## 설계 기록 · 훈련 시퀀스와 속도 확정

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-10](ARD-10.md) → [SOC-10](SOC-10.md) → [SS-TRAIN](SS-TRAIN.md) → [UCIE-TRAIN](IP-UCIE-TRAIN.md) → V-UCIE-TRAIN

**신규 검증 · 시험 예정**

RTL의 AFE 응답은 전기적 여유의 증거가 아니다.

## 시험과 합격 기준

Tx·Rx 주도 점검 및 눈 폭 스윕, 각 훈련 단계의 성공·거부·시간 초과를 주입한다. 최종 속도 불일치 및 훈련 실패 상태에서 Active 진입이 0건이어야 한다.

## 기존 시험을 조사할 출발점

[need/phy](V-hbf-phy.md) · [ucie/1064](V-ucie-1064.md)

이 조건의 신규 실행 결과는 아직 없다. 기존 시험의 구성과 적용 범위를 먼저 확인한다.

## 물리 범위

[phy · external](PNR-phy.md)

[상태 해석](../method.md)
