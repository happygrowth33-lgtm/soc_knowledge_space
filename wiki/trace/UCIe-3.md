# UCIe 3.0 · 3 D2D 어댑터

[홈](../../README.md) · [ARD](../ARD.md) · [추적표](index.md) · [신규 조건](proposals.md) · [규격 색인](UCIe.md)

대상·조건부·검토·제외안은 단일 UCIe-A x64 32 GT/s HBF에 대한 분류 초안이다. 가장 구체적인 상위 분류를 상속하며 절 안의 조항마다 적용 여부가 다를 수 있다. 페이지는 해당 제목에서 다음 제목 직전까지다. 직접 인용이 없는 절은 추가 심사가 필요하다.

의무·권고·허용은 각각 표현이 나온 행 수다. 같은 행에 여러 유형이 있을 수 있다.

| 절 | PDF 쪽 | 분류 기준 절 | 설계 주제 | 범위 | 후보 행 | 의무 | 권고 | 허용 | 직접 연결 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| §3.0 | 58–59 | 3 | Die-to-Die 어댑터 | 대상 | 1 | 1 | 0 | 0 | [UCIE-NEG](IP-UCIE-NEG.md) |
| §3.1 | 59–61 | 3.1 | 여러 스택 다중화 | 제외안 | 23 | 18 | 0 | 5 | [UCIE-SCOPE](IP-UCIE-SCOPE.md) |
| §3.2 | 62 | 3.2 | 초기화와 FDI 개방 | 대상 | 0 | 0 | 0 | 0 | [UCIE-GATE](IP-UCIE-GATE.md) |
| §3.2.1 | 62 | 3.2 | 초기화와 FDI 개방 | 대상 | 1 | 1 | 0 | 0 | [UCIE-NEG](IP-UCIE-NEG.md) |
| §3.2.1.1 | 62–63 | 3.2 | 초기화와 FDI 개방 | 대상 | 4 | 4 | 0 | 0 | [UCIE-NEG](IP-UCIE-NEG.md) |
| §3.2.1.2 | 63–70 | 3.2.1.2 | 상대와 능력 교환 | 대상 | 78 | 66 | 0 | 12 | [UCIE-NEG](IP-UCIE-NEG.md) · [UCIE-VENDOR](IP-UCIE-VENDOR.md) · [UCIE-BER](IP-UCIE-BER.md) |
| §3.2.1.3 | 70–71 | 3.2 | 초기화와 FDI 개방 | 대상 | 1 | 0 | 0 | 1 | [UCIE-GATE](IP-UCIE-GATE.md) · [UCIE-AOU](IP-UCIE-AOU.md) |
| §3.3 | 71 | 3.3 | 형식별 어댑터 처리 | 검토 | 0 | 0 | 0 | 0 | [UCIE-FORMAT](IP-UCIE-FORMAT.md) |
| §3.3.1 | 71 | 3.3.1 | Raw 전송 | 제외안 | 1 | 1 | 0 | 0 | — |
| §3.3.2 | 71–72 | 3.3.2 | 68 B | 제외안 | 5 | 3 | 1 | 1 | — |
| §3.3.2.1 | 73–75 | 3.3.2 | 68 B | 제외안 | 20 | 13 | 4 | 3 | — |
| §3.3.3 | 75–80 | 3.3.3 | 표준 256 B | 제외안 | 15 | 10 | 1 | 4 | — |
| §3.3.4 | 80–84 | 3.3.4 | 저지연 256 B 헤더·배치 | 대상 | 21 | 5 | 2 | 14 | [UCIE-FORMAT](IP-UCIE-FORMAT.md) · [UCIE-HDR](IP-UCIE-HDR.md) · [UCIE-CRC](IP-UCIE-CRC.md) |
| §3.3.5 | 84–85 | 3.3.5 | 형식 구현 제약 | 대상 | 21 | 10 | 2 | 12 | [UCIE-FORMAT](IP-UCIE-FORMAT.md) |
| §3.4 | 85–88 | 3.4 | 프로토콜과 형식 합의 | 대상 | 16 | 7 | 0 | 9 | [UCIE-NEG](IP-UCIE-NEG.md) |
| §3.5 | 89–90 | 3.5 | LSM 상태 계층 | 대상 | 14 | 14 | 0 | 0 | [UCIE-REPLAY](IP-UCIE-REPLAY.md) · [UCIE-STATE](IP-UCIE-STATE.md) |
| §3.6 | 90–91 | 3.6 | L1·L2와 거절 처리 | 조건부 | 10 | 8 | 0 | 2 | [UCIE-PM](IP-UCIE-PM.md) |
| §3.7 | 92 | 3.7 | CRC 계산 | 대상 | 2 | 2 | 0 | 0 | [UCIE-CRC](IP-UCIE-CRC.md) · [UCIE-VENDOR](IP-UCIE-VENDOR.md) · [UCIE-CANCEL](IP-UCIE-CANCEL.md) |
| §3.8 | 93–94 | 3.8 | Retry · ACK/NAK · 순번 | 대상 | 22 | 16 | 2 | 4 | [UCIE-HDR](IP-UCIE-HDR.md) · [UCIE-REPLAY](IP-UCIE-REPLAY.md) · [UCIE-LOSS](IP-UCIE-LOSS.md) · [UCIE-STATE](IP-UCIE-STATE.md) · [UCIE-BER](IP-UCIE-BER.md) |
| §3.9 | 95–97 | 3.9 | 운영 중 패리티 검사 | 조건부 | 15 | 13 | 0 | 3 | [UCIE-PARITY](IP-UCIE-PARITY.md) |
