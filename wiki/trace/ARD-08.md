# Keep NAND fast and reliable over time

`ARD-08` · [Guide](../guide.md) · [Design status](../../index.html)

Measure how much data the flash can supply after retries, maintenance and thermal limits. Check how wear changes the result.

SoC requirement · [SOC-08](SOC-08.md)

## 설계 기록 · HBF용 NAND의 공급량과 수명

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

고성능 NAND가 장시간 가중치를 읽을 때 데이터 무결성, 전력 한도와 복구 가능성을 동시에 유지한다.

## 근거

ARD-01·03·06 및 OCP HBF 0.7.0 표 2~4. 128 플레인과 2 µs는 프로젝트 가정이다.

## 배정된 SoC 요구사항

[SOC-08](SOC-08.md) · SG3 피크 192 GB/s × 16채널에 필요한 병렬성과 읽기 지연을 산정하고 실측한다. ECC, 리프레시, FTL, 온도 제어를 켠 상태의 지속값과 구별한다.

## 검토 조건

모델 상한, 매체 실측, 패키지 전력·열, 제품 신뢰성 한계의 근거를 분리한다. 실측 없는 가정으로 SG3나 수명을 승인하지 않는다.
