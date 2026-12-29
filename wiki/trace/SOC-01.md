# Read from all channels at once

`SOC-01` · [Guide](../guide.md) · [Design status](../../index.html)

Measure useful bytes across all 16 independent channels. Verify that the host can read 3.072 TB/s from one stack at speed grade 3.

Architecture goal · [ARD-01](ARD-01.md)

| Subsystem | What it must do |
| --- | --- |
| [Channel bandwidth](SS-IO.md) | Count completed bytes on all active ports during one shared time window. |
| [Host reads](SS-READ.md) | Preserve response order for each ID and return the correct page data and status after writes. |
| [Host writes](SS-WRITE.md) | Assemble 4 KiB pages and wait for a final result before acknowledging each write. |

## 설계 기록 · 스택 대역폭과 호스트 I/O

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → SOC-01

SG3의 16개 채널 각각에서 유효 읽기 192 GB/s를 같은 측정 구간에 확보한다. 스택 합계는 3.072 TB/s 이상이며 처리 중 요청의 주소·순서·상태가 보존되어야 한다.

실제 전체 채널, 온도 조건, 계측 구간을 명시한 결과가 필요하다. 단일 채널 외삽과 냉각 모델을 분리한다.

## 하위 검증 기준선

16건 · blocked 1 · deferred 1 · gap 11 · pass 3

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [채널과 자원](SS-IO.md) | 독립 채널 수와 포트 구성을 식별하고 동시에 전송한 유효 바이트로 등급별 성능을 판정한다. | 5 |
| [호스트 읽기](SS-READ.md) | 페이지 내 읽기 조각과 동일 ID 응답의 순서, 쓰기 뒤 가시성과 상태 코드를 보존한다. | 5 |
| [호스트 쓰기](SS-WRITE.md) | 조각을 4 KiB로 조립하고 완료가 확정된 뒤 응답한다. 실패 범위와 시간 제한을 확인한다. | 6 |
