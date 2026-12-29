# Connect dies from different suppliers

`SOC-02` · [Guide](../guide.md) · [Design status](../../index.html)

Agree on Streaming Format 6 and the HBF profile for AXI over UCIe. Recover from errors without losing requests or sending responses to the wrong host.

Architecture goal · [ARD-02](ARD-02.md)

| Subsystem | What it must do |
| --- | --- |
| [UCIe adapter and PHY](SS-ADAPTER.md) | Agree on a mode, handle retries and retrain the link. Measure electrical limits on a physical link. |
| [AXI over UCIe](SS-AOU.md) | Check field widths, flow control and HBF messages against an independent implementation. |

## 설계 기록 · 다이 간 상호운용

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → SOC-02

UCIe Streaming Format 6 전송과 AoU HBF Profile을 협상한다. CRC 오류와 재전송, 단절을 처리하고 ID·USER·SYNC와 응답 귀속을 보존한다.

독립 상대 장치, 재훈련과 오류 주입, 실물 PHY 측정이 필요하다. 내부 확장 모드는 별도 시험으로 다룬다.

## 하위 검증 기준선

20건 · blocked 2 · deferred 1 · gap 9 · pass 8

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [UCIe 어댑터와 PHY](SS-ADAPTER.md) | 상대와 모드·상태를 합의하고 전송 오류와 재훈련을 처리한다. 전기 조건은 실물 링크에서 측정한다. | 11 |
| [AXI over UCIe](SS-AOU.md) | 채널별 흐름 제어와 필드 폭을 지키고 HBF Profile의 메시지를 독립 상대와 교환한다. | 9 |
