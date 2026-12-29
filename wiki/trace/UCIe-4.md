# UCIe 3.0 · 4 논리 PHY

[홈](../../README.md) · [ARD](../ARD.md) · [추적표](index.md) · [신규 조건](proposals.md) · [규격 색인](UCIe.md)

대상·조건부·검토·제외안은 단일 UCIe-A x64 32 GT/s HBF에 대한 분류 초안이다. 가장 구체적인 상위 분류를 상속하며 절 안의 조항마다 적용 여부가 다를 수 있다. 페이지는 해당 제목에서 다음 제목 직전까지다. 직접 인용이 없는 절은 추가 심사가 필요하다.

의무·권고·허용은 각각 표현이 나온 행 수다. 같은 행에 여러 유형이 있을 수 있다.

| 절 | PDF 쪽 | 분류 기준 절 | 설계 주제 | 범위 | 후보 행 | 의무 | 권고 | 허용 | 직접 연결 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| §4.0 | 98 | 4 | 논리 PHY | 대상 | 1 | 1 | 0 | 0 | [UCIE-SBINIT](IP-UCIE-SBINIT.md) |
| §4.1 | 98 | 4.1 | 레인별 데이터 전달 | 대상 | 0 | 0 | 0 | 0 | [UCIE-LANE](IP-UCIE-LANE.md) |
| §4.1.1 | 98–100 | 4.1 | 레인별 데이터 전달 | 대상 | 0 | 0 | 0 | 0 | [UCIE-LANE](IP-UCIE-LANE.md) |
| §4.1.2 | 100–101 | 4.1.2 | Valid 경계 | 대상 | 0 | 0 | 0 | 0 | [UCIE-LANE](IP-UCIE-LANE.md) |
| §4.1.2.1 | 101 | 4.1.2.1 | 리타이머 프레이밍 | 제외안 | 2 | 1 | 0 | 1 | — |
| §4.1.3 | 101 | 4.1.3 | 클록 게이팅 | 대상 | 2 | 2 | 0 | 0 | [UCIE-CLOCK](IP-UCIE-CLOCK.md) |
| §4.1.4 | 101 | 4.1.4 | 상시 클록 | 조건부 | 1 | 1 | 0 | 0 | [UCIE-CLOCK](IP-UCIE-CLOCK.md) |
| §4.1.5 | 102 | 4.1.5 | 사이드밴드 직렬 전송 | 대상 | 0 | 0 | 0 | 0 | [UCIE-SBINIT](IP-UCIE-SBINIT.md) · [UCIE-SBPHY](IP-UCIE-SBPHY.md) |
| §4.1.5.1 | 102–103 | 4.1.5.1 | PMO | 조건부 | 6 | 6 | 0 | 0 | — |
| §4.1.5.2 | 103 | 4.1.5.2 | 우선순위 패킷 | 조건부 | 6 | 5 | 0 | 1 | — |
| §4.1.5.2.1 | 103–104 | 4.1.5.2 | 우선순위 패킷 | 조건부 | 5 | 2 | 0 | 3 | — |
| §4.2 | 104–105 | 4.2 | 레인 반전 | 대상 | 3 | 3 | 0 | 0 | [UCIE-LANE](IP-UCIE-LANE.md) |
| §4.2.1 | 105–106 | 4.2 | 레인 반전 | 대상 | 0 | 0 | 0 | 0 | [UCIE-LANE](IP-UCIE-LANE.md) |
| §4.3 | 107 | 4.3 | 레인 수리와 예비선 | 대상 | 1 | 1 | 0 | 0 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.3.1 | 107–108 | 4.3 | 레인 수리와 예비선 | 대상 | 1 | 0 | 1 | 0 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.3.2 | 109 | 4.3 | 레인 수리와 예비선 | 대상 | 0 | 0 | 0 | 0 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.3.3 | 109 | 4.3 | 레인 수리와 예비선 | 대상 | 0 | 0 | 0 | 0 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.3.3.1 | 109–110 | 4.3 | 레인 수리와 예비선 | 대상 | 2 | 2 | 0 | 0 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.3.3.2 | 111–112 | 4.3 | 레인 수리와 예비선 | 대상 | 3 | 3 | 0 | 0 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.3.3.3 | 113 | 4.3 | 레인 수리와 예비선 | 대상 | 0 | 0 | 0 | 0 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.3.3.3.1 | 113 | 4.3 | 레인 수리와 예비선 | 대상 | 0 | 0 | 0 | 0 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.3.3.3.2 | 113 | 4.3.3.3.2 | x32 단일 수리 | 제외안 | 0 | 0 | 0 | 0 | — |
| §4.3.3.4 | 114 | 4.3 | 레인 수리와 예비선 | 대상 | 0 | 0 | 0 | 0 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.3.3.4.1 | 114 | 4.3 | 레인 수리와 예비선 | 대상 | 0 | 0 | 0 | 0 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.3.3.4.2 | 115 | 4.3.3.4.2 | x32 이중 수리 | 제외안 | 0 | 0 | 0 | 0 | — |
| §4.3.4 | 115–116 | 4.3 | 레인 수리와 예비선 | 대상 | 0 | 0 | 0 | 0 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.3.5 | 116–118 | 4.3 | 레인 수리와 예비선 | 대상 | 1 | 1 | 0 | 0 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.3.6 | 118 | 4.3 | 레인 수리와 예비선 | 대상 | 0 | 0 | 0 | 0 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.3.7 | 118–119 | 4.3.7 | 표준 패키지 폭 축소 | 제외안 | 0 | 0 | 0 | 0 | — |
| §4.4 | 119–120 | 4.4 | 훈련용 패턴과 스크램블 | 대상 | 2 | 2 | 0 | 0 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.4.1 | 120–123 | 4.4 | 훈련용 패턴과 스크램블 | 대상 | 2 | 0 | 0 | 2 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5 | 124–125 | 4.5 | 훈련과 기동 | 대상 | 6 | 5 | 0 | 1 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.1 | 125 | 4.5 | 훈련과 기동 | 대상 | 0 | 0 | 0 | 0 | [UCIE-SBINIT](IP-UCIE-SBINIT.md) |
| §4.5.1.1 | 125–127 | 4.5 | 훈련과 기동 | 대상 | 7 | 5 | 0 | 2 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.1.2 | 127–128 | 4.5 | 훈련과 기동 | 대상 | 3 | 2 | 0 | 1 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.1.3 | 128–129 | 4.5 | 훈련과 기동 | 대상 | 2 | 1 | 0 | 1 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.1.4 | 129–130 | 4.5 | 훈련과 기동 | 대상 | 3 | 2 | 0 | 1 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.2 | 130 | 4.5.2 | 리타이머 포함 훈련 | 제외안 | 3 | 1 | 0 | 2 | [UCIE-SCOPE](IP-UCIE-SCOPE.md) |
| §4.5.3 | 131 | 4.5 | 훈련과 기동 | 대상 | 0 | 0 | 0 | 0 | [UCIE-SBINIT](IP-UCIE-SBINIT.md) |
| §4.5.3.1 | 132 | 4.5.3.1 | RESET | 대상 | 6 | 2 | 0 | 4 | [UCIE-SBINIT](IP-UCIE-SBINIT.md) |
| §4.5.3.2 | 133–136 | 4.5.3.2 | SBINIT | 대상 | 37 | 32 | 0 | 5 | [UCIE-SBINIT](IP-UCIE-SBINIT.md) |
| §4.5.3.3 | 136–137 | 4.5.3.3 | MBINIT · 파라미터와 수리 | 대상 | 1 | 0 | 0 | 1 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.5.3.3.1 | 137–146 | 4.5.3.3 | MBINIT · 파라미터와 수리 | 대상 | 36 | 28 | 3 | 5 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.5.3.3.2 | 146 | 4.5.3.3 | MBINIT · 파라미터와 수리 | 대상 | 3 | 2 | 0 | 1 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.5.3.3.3 | 146–149 | 4.5.3.3 | MBINIT · 파라미터와 수리 | 대상 | 15 | 14 | 0 | 1 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.5.3.3.4 | 149–151 | 4.5.3.3 | MBINIT · 파라미터와 수리 | 대상 | 25 | 24 | 0 | 1 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.5.3.3.5 | 151–153 | 4.5.3.3 | MBINIT · 파라미터와 수리 | 대상 | 18 | 16 | 0 | 2 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.5.3.3.6 | 153–155 | 4.5.3.3 | MBINIT · 파라미터와 수리 | 대상 | 18 | 17 | 0 | 1 | [UCIE-REPAIR](IP-UCIE-REPAIR.md) |
| §4.5.3.4 | 155–156 | 4.5.3.4 | MBTRAIN · 기준 전압과 타이밍 | 대상 | 4 | 2 | 0 | 2 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.4.1 | 156–157 | 4.5.3.4 | MBTRAIN · 기준 전압과 타이밍 | 대상 | 10 | 9 | 1 | 1 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.4.2 | 157 | 4.5.3.4 | MBTRAIN · 기준 전압과 타이밍 | 대상 | 7 | 6 | 0 | 1 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.4.3 | 158 | 4.5.3.4 | MBTRAIN · 기준 전압과 타이밍 | 대상 | 5 | 5 | 0 | 0 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.4.4 | 158 | 4.5.3.4 | MBTRAIN · 기준 전압과 타이밍 | 대상 | 5 | 3 | 0 | 2 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.4.5 | 158–159 | 4.5.3.4 | MBTRAIN · 기준 전압과 타이밍 | 대상 | 8 | 6 | 0 | 3 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.4.6 | 159–160 | 4.5.3.4 | MBTRAIN · 기준 전압과 타이밍 | 대상 | 7 | 6 | 1 | 0 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.4.7 | 160 | 4.5.3.4 | MBTRAIN · 기준 전압과 타이밍 | 대상 | 10 | 7 | 1 | 2 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.4.8 | 161 | 4.5.3.4 | MBTRAIN · 기준 전압과 타이밍 | 대상 | 8 | 8 | 0 | 0 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.4.9 | 161–162 | 4.5.3.4 | MBTRAIN · 기준 전압과 타이밍 | 대상 | 9 | 7 | 0 | 3 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.4.10 | 162–164 | 4.5.3.4 | MBTRAIN · 기준 전압과 타이밍 | 대상 | 16 | 9 | 0 | 7 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.4.11 | 164 | 4.5.3.4 | MBTRAIN · 기준 전압과 타이밍 | 대상 | 6 | 6 | 0 | 0 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.4.12 | 164–167 | 4.5.3.4 | MBTRAIN · 기준 전압과 타이밍 | 대상 | 43 | 43 | 0 | 0 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.4.13 | 167–168 | 4.5.3.4 | MBTRAIN · 기준 전압과 타이밍 | 대상 | 13 | 13 | 0 | 0 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.5 | 168 | 4.5.3.5 | LINKINIT | 대상 | 1 | 1 | 0 | 0 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.6 | 168 | 4.5.3.6 | ACTIVE | 대상 | 0 | 0 | 0 | 0 | [UCIE-TRAIN](IP-UCIE-TRAIN.md) |
| §4.5.3.7 | 168–169 | 4.5.3.7 | PHYRETRAIN | 대상 | 7 | 7 | 0 | 0 | [UCIE-STATE](IP-UCIE-STATE.md) · [UCIE-RECAL](IP-UCIE-RECAL.md) |
| §4.5.3.7.1 | 170 | 4.5.3.7 | PHYRETRAIN | 대상 | 8 | 8 | 0 | 0 | [UCIE-STATE](IP-UCIE-STATE.md) |
| §4.5.3.7.2 | 170 | 4.5.3.7 | PHYRETRAIN | 대상 | 9 | 9 | 0 | 0 | [UCIE-STATE](IP-UCIE-STATE.md) |
| §4.5.3.7.3 | 171 | 4.5.3.7 | PHYRETRAIN | 대상 | 5 | 5 | 0 | 0 | [UCIE-STATE](IP-UCIE-STATE.md) |
| §4.5.3.7.4 | 171 | 4.5.3.7 | PHYRETRAIN | 대상 | 4 | 4 | 0 | 0 | [UCIE-STATE](IP-UCIE-STATE.md) |
| §4.5.3.8 | 171–172 | 4.5.3.8 | TRAINERROR | 대상 | 8 | 6 | 1 | 1 | [UCIE-SBINIT](IP-UCIE-SBINIT.md) · [UCIE-RECAL](IP-UCIE-RECAL.md) |
| §4.5.3.9 | 172 | 4.5.3.9 | L1·L2 | 조건부 | 3 | 2 | 0 | 1 | [UCIE-PM](IP-UCIE-PM.md) |
| §4.5.3.9.1 | 172–173 | 4.5.3.9 | L1·L2 | 조건부 | 8 | 5 | 0 | 3 | — |
| §4.6 | 173–174 | 4.6 | 운영 중 재보정 | 조건부 | 15 | 7 | 4 | 4 | [UCIE-RECAL](IP-UCIE-RECAL.md) |
| §4.7 | 175 | 4.7 | 멀티모듈 | 제외안 | 3 | 1 | 0 | 2 | [UCIE-SCOPE](IP-UCIE-SCOPE.md) |
| §4.7.1 | 175–178 | 4.7 | 멀티모듈 | 제외안 | 10 | 7 | 0 | 3 | — |
| §4.7.1.1 | 178 | 4.7 | 멀티모듈 | 제외안 | 1 | 1 | 0 | 0 | — |
| §4.7.1.2 | 178–179 | 4.7 | 멀티모듈 | 제외안 | 0 | 0 | 0 | 0 | — |
| §4.7.1.2.1 | 179–180 | 4.7 | 멀티모듈 | 제외안 | 3 | 1 | 0 | 2 | — |
| §4.7.1.2.2 | 180 | 4.7 | 멀티모듈 | 제외안 | 0 | 0 | 0 | 0 | — |
| §4.7.1.2.3 | 180–181 | 4.7 | 멀티모듈 | 제외안 | 0 | 0 | 0 | 0 | — |
| §4.7.2 | 181–182 | 4.7 | 멀티모듈 | 제외안 | 4 | 3 | 0 | 1 | — |
| §4.8 | 182–183 | 4.8 | 관리 메시지 중재 | 조건부 | 2 | 1 | 1 | 0 | [UCIE-MGMT](IP-UCIE-MGMT.md) |
