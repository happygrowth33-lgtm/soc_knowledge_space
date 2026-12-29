# Connect dies from different suppliers

`ARD-02` · [Guide](../guide.md) · [Design status](../../index.html)

Agree on Streaming Format 6 and the HBF profile for AXI over UCIe. Recover from errors without losing requests or sending responses to the wrong host.

SoC requirement · [SOC-02](SOC-02.md)

## 설계 기록 · 다이 간 상호운용

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

서로 다른 설계자가 만든 호스트와 베이스 다이가 같은 인터페이스로 기동하고 장애에서 복구해야 한다.

## 근거

HBF §5~6, UCIe 3.0 §3, AoU 0.8 Appendix D

## 배정된 SoC 요구사항

[SOC-02](SOC-02.md) · UCIe Streaming Format 6 전송과 AoU HBF Profile을 협상한다. CRC 오류와 재전송, 단절을 처리하고 ID·USER·SYNC와 응답 귀속을 보존한다.

## 검토 조건

독립 상대 장치, 재훈련과 오류 주입, 실물 PHY 측정이 필요하다. 내부 확장 모드는 별도 시험으로 다룬다.
