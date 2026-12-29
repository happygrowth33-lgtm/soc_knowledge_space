# Flash link endpoint

**Micro Architecture Planning** · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md) · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md) · [MA-ID · Transaction identity](../microarchitecture/MA-ID.md) · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md) · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md) · [MA-PROFILE · HBF streaming profile](../microarchitecture/MA-PROFILE.md) · [MA-PROPOSED-IFACE · UCIe boundary handshakes](../microarchitecture/MA-PROPOSED-IFACE.md) · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md) · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md) · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md) · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md)

`PNR-hbf_link_dev` · [Guide](../guide.md) · [Design status](../../index.html)

Carry AXI traffic over UCIe on the flash side.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/hbf_link_dev)

## 설계 기록 · hbf_link_dev

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

AXI over UCIe, side of the flash

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1 | 127,542 | 57 | 1,002 / 748 | 0 routing violations; 5 slow edges |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/grades](IP-hbf-grades.md) | 속도 등급과 채널별 AXI 포트 | partial | [gap](V-hbf-grades.md) |
| [need/geometry](IP-hbf-geometry.md) | 다이·플레인·페이지 구성 정보 | full | [gap](V-hbf-geometry.md) |
| [need/ucie](IP-hbf-ucie.md) | AXI 전송과 UCIe CRC·재시도 | partial | [blocked](V-hbf-ucie.md) |
| [ucie/971](IP-ucie-971.md) | 양단 단절 보고와 복구 | full | [pass](V-ucie-971.md) |
| [ucie/1064](IP-ucie-1064.md) | 기동 순서와 조기 요청 | full | [blocked](V-ucie-1064.md) |
| [ucie/1314](IP-ucie-1314.md) | AXI 응답 귀속 | full | [pass](V-ucie-1314.md) |
| [ucie/3357](IP-ucie-3357.md) | 채널별 흐름 제어 | full | [pass](V-ucie-3357.md) |
| [ucie/3360](IP-ucie-3360.md) | 호스트 데이터 폭 변환 | absent | [gap](V-ucie-3360.md) |
| [ucie/3366.1](IP-ucie-3366.1.md) | Sync 메시지 | absent | [gap](V-ucie-3366.1.md) |
| [ucie/3366.2](IP-ucie-3366.2.md) | 8비트 SYNC | absent | [gap](V-ucie-3366.2.md) |
| [ucie/3366.3](IP-ucie-3366.3.md) | 9비트 USER | partial | [gap](V-ucie-3366.3.md) |
| [ucie/3366.4](IP-ucie-3366.4.md) | 14비트 ID | partial | [gap](V-ucie-3366.4.md) |
| [ucie/3366.5](IP-ucie-3366.5.md) | Error 메시지 | absent | [gap](V-ucie-3366.5.md) |

## 신규 조건 · not_run

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-BW-04](IP-NAND-BW-04.md) | 속도 등급과 스택 구성 | unassessed | [시험 예정](V-NAND-BW-04.md) |
| [UCIE-NEG](IP-UCIE-NEG.md) | Streaming과 Format 6의 양단 협상 | unassessed | [시험 예정](V-UCIE-NEG.md) |
| [UCIE-GATE](IP-UCIE-GATE.md) | 링크 기동과 첫 거래 경계 | unassessed | [차단](V-UCIE-GATE.md) |
| [UCIE-FORMAT](IP-UCIE-FORMAT.md) | Format 6 바이트 소유권 | unassessed | [시험 예정](V-UCIE-FORMAT.md) |
| [UCIE-AOU](IP-UCIE-AOU.md) | AoU HBF Profile 선택과 Sync | unassessed | [차단](V-UCIE-AOU.md) |
| [UCIE-AXI](IP-UCIE-AXI.md) | 다중 포트 AXI 식별과 크레딧 | unassessed | [차단](V-UCIE-AXI.md) |
| [UCIE-AOUERR](IP-UCIE-AOUERR.md) | AoU 오류 메시지 책임 | unassessed | [차단](V-UCIE-AOUERR.md) |
| [UCIE-STATE](IP-UCIE-STATE.md) | 재훈련과 세션 보존 | unassessed | [시험 예정](V-UCIE-STATE.md) |
| [UCIE-CANCEL](IP-UCIE-CANCEL.md) | 저지연 플릿의 수신 취소 | unassessed | [시험 예정](V-UCIE-CANCEL.md) |
