# Protect data in transit over UCIe

`SOC-09` · [Guide](../guide.md) · [Design status](../../index.html)

Send HBF requests over UCIe 3.0 and verify the data, order and number of completions after stalls, errors and retries.

Architecture goal · [ARD-09](ARD-09.md)

| Subsystem | What it must do |
| --- | --- |
| [AXI streaming](SS-STREAM.md) | Negotiate Format 6 and verify data, flow control and responses under the HBF profile. |
| [Link retries](SS-REPLAY.md) | Check CRC coverage, sequence numbers and replay after a loss, duplicate or retraining event. |
| [FDI and RDI](SS-IFACE.md) | Vary reset, cancellation and backpressure timing on both interfaces. |
| [Sideband traffic](SS-SB.md) | Route requests, track credits and complete transactions in order even after an error. |

## 설계 기록 · HBF 전송과 UCIe 3.0 데이터 무결성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-09](ARD-09.md) → SOC-09

단일 UCIe-A 모듈에서 Streaming Format 6과 HBF 프로파일을 검증한다. FDI·RDI·사이드밴드, CRC와 재전송 경계에서 데이터 오인도와 중복 완료는 0건이어야 한다.

기본 상호운용 시험은 전용 확장을 끈다. 전용 모드는 양단 협상과 독립 대조가 필요하다. 동종 RTL 루프백만으로 독립 호환성을 판정하지 않는다.

## 하위 검증 계획

22건 · 시험 예정 14 · 조건부 3 · 차단 5

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [프로토콜 선택과 AXI 전송](SS-STREAM.md) | Streaming·Format 6 협상과 AoU HBF 프로파일의 데이터·흐름 제어·상태 귀속을 확인한다. | 7 |
| [어댑터와 재전송](SS-REPLAY.md) | 헤더와 CRC의 보호 구간, 순번 순환과 재전송 버퍼, 유실·중복·재훈련 시 처리를 점검한다. | 8 |
| [FDI와 RDI 경계](SS-IFACE.md) | 각 인터페이스의 리셋·핸드셰이크·취소·역압·상태 전이를 서로 다른 타이밍으로 검증한다. | 4 |
| [사이드밴드 패킷과 진행 보장](SS-SB.md) | 레지스터와 메시지의 라우팅, 크레딧, 완료 순서와 오류 복구를 검증한다. | 3 |
