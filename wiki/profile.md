# AoU HBF Profile의 적용 범위

[다이 간 상호운용](trace/ARD-02.md) → [SOC-02](trace/SOC-02.md) → [AXI over UCIe](trace/SS-AOU.md) → [협상과 Sync](trace/IP-ucie-3366.1.md)

[OCP HBF](../raw/README.md) PDF p.78 §6은 HBF Profile의 기능 다섯 가지를 요구한다. [AoU 0.8](https://www.openchipletatlas.org/specifications/aou/0.8) PDF p.61~75에 Appendix D가 있다. D.1의 프로파일은 개발 중이며 식별값은 `ProfileID=1, ProfileRev=0, ProfileOpt=0`이다. D.2 표 32~44와 뒤의 배치 그림을 함께 읽는다.

| 구현해야 할 기능 | 확인 지점 | 판정 조건 |
|---|---|---|
| [Sync 메시지](trace/V-ucie-3366.1.md) | AoU PDF p.67 표 44 | 협상 뒤 최초 Sync의 송수신과 누락 처리를 확인한다. |
| [8비트 SYNC](trace/V-ucie-3366.2.md) | 표 32~43의 해당 메시지 | 필드가 분할된 경우 수신 복원까지 확인한다. |
| [9비트 USER](trace/V-ucie-3366.3.md) | 요청·데이터·응답 | 각 비트를 단독으로 전환해 상대편 해석을 비교한다. |
| [14비트 ID](trace/V-ucie-3366.4.md) | 요청 ID, 응답 ID | 여러 포트에서 같은 번호를 사용해 응답이 원래 요청에만 돌아가는지 확인한다. |
| [Error 메시지](trace/V-ucie-3366.5.md) | HBF §6 | 이 판본의 표 32~44에서 별도의 Error 메시지 인코딩을 확인하지 못했다. 제공자 확인 전에는 예약 코드를 임의로 배정하지 않는다. |

현재 [hbf_link_cfg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/link/hbf_link_cfg.sv)는 Basic Profile 0을 요구한다. 양단의 전용 필드 활용은 외부 호환성을 입증하지 않는다. 프로파일 비교값만 바꾸면 데이터 배치가 맞지 않는 상대와 연결될 수 있다. 인코더·디코더, 흐름 제어와 응답 경로를 함께 변경하고 독립 상대와 대조해야 한다.

[UCIe 어댑터](link.md) · [설계 블록](trace/PNR-hbf_link_dev.md) · [홈](../README.md)
