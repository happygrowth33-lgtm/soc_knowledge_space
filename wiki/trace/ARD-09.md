# Protect data in transit over UCIe

`ARD-09` · [Guide](../guide.md) · [Design status](../../index.html)

Send HBF requests over UCIe 3.0 and verify the data, order and number of completions after stalls, errors and retries.

SoC requirement · [SOC-09](SOC-09.md)

## 설계 기록 · HBF 전송과 UCIe 3.0 데이터 무결성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

독립된 호스트와 HBF 채널이 같은 형식으로 연결되고 오류·역압·재훈련 중에도 거래의 내용과 순서를 지킨다.

## 근거

ARD-02의 상세화. UCIe 3.0 §§1~4, 7, 10, OCP HBF §§5~6, AoU 0.8 부록 D.

## 배정된 SoC 요구사항

[SOC-09](SOC-09.md) · 단일 UCIe-A 모듈에서 Streaming Format 6과 HBF 프로파일을 검증한다. FDI·RDI·사이드밴드, CRC와 재전송 경계에서 데이터 오인도와 중복 완료는 0건이어야 한다.

## 검토 조건

기본 상호운용 시험은 전용 확장을 끈다. 전용 모드는 양단 협상과 독립 대조가 필요하다. 동종 RTL 루프백만으로 독립 호환성을 판정하지 않는다.
