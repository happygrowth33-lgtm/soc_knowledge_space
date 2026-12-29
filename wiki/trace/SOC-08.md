# Keep NAND fast and reliable over time

`SOC-08` · [Guide](../guide.md) · [Design status](../../index.html)

Measure how much data the flash can supply after retries, maintenance and thermal limits. Check how wear changes the result.

Architecture goal · [ARD-08](ARD-08.md)

| Subsystem | What it must do |
| --- | --- |
| [NAND bandwidth](SS-SUPPLY.md) | Compare the limits of planes, logical units, the scheduler and the bus with measured throughput. |
| [Read recovery](SS-MARGIN.md) | Verify the stored layout, correction limits and the version returned after a retry. |
| [Device lifetime](SS-LIFE.md) | Measure the effects of wear, heat, read disturb and power loss. Check the warnings firmware receives. |

## 설계 기록 · HBF용 NAND의 공급량과 수명

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → SOC-08

SG3 피크 192 GB/s × 16채널에 필요한 병렬성과 읽기 지연을 산정하고 실측한다. ECC, 리프레시, FTL, 온도 제어를 켠 상태의 지속값과 구별한다.

모델 상한, 매체 실측, 패키지 전력·열, 제품 신뢰성 한계의 근거를 분리한다. 실측 없는 가정으로 SG3나 수명을 승인하지 않는다.

## 하위 검증 계획

12건 · 시험 예정 7 · 조건부 1 · 차단 4

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [NAND 병렬성과 유효 공급량](SS-SUPPLY.md) | 스케줄러·플레인·LUN·버스 한계와 실측 대역폭을 분리해 산정하고 채널 동시성을 확인한다. | 4 |
| [저장 형식과 판독 복구](SS-MARGIN.md) | 코드워드 배치부터 재시도·세대 충돌까지 데이터 반환과 오류 보고를 대조한다. | 4 |
| [열·내구성·FTL 운영](SS-LIFE.md) | 마모·교란·전원 장애·열 제한과 FW 경보를 묶어 장시간 운용 조건을 관리한다. | 4 |
