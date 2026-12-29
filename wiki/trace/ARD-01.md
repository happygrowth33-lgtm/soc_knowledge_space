# Read from all channels at once

`ARD-01` · [Guide](../guide.md) · [Design status](../../index.html)

Measure useful bytes across all 16 independent channels. Verify that the host can read 3.072 TB/s from one stack at speed grade 3.

SoC requirement · [SOC-01](SOC-01.md)

## 설계 기록 · 스택 대역폭과 호스트 I/O

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

모델의 가중치를 4개의 HBF 스택에 분산해 공급한다. 각 스택의 최대 전송률과 지속 전송률을 구분한다.

## 근거

HBF p.16 표 2와 설계 문서의 성능 모델

## 배정된 SoC 요구사항

[SOC-01](SOC-01.md) · SG3의 16개 채널 각각에서 유효 읽기 192 GB/s를 같은 측정 구간에 확보한다. 스택 합계는 3.072 TB/s 이상이며 처리 중 요청의 주소·순서·상태가 보존되어야 한다.

## 검토 조건

실제 전체 채널, 온도 조건, 계측 구간을 명시한 결과가 필요하다. 단일 채널 외삽과 냉각 모델을 분리한다.
