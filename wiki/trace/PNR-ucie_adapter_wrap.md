# UCIe adapter

**Micro Architecture Planning** · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md) · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md) · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md) · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md) · [MA-LOG · Channel event capture](../microarchitecture/MA-LOG.md) · [MA-PROFILE · HBF streaming profile](../microarchitecture/MA-PROFILE.md) · [MA-PROPOSED-COMPLY · Link compliance plan](../microarchitecture/MA-PROPOSED-COMPLY.md) · [MA-PROPOSED-IFACE · UCIe boundary handshakes](../microarchitecture/MA-PROPOSED-IFACE.md) · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md) · [MA-PROPOSED-SB · Sideband transaction control](../microarchitecture/MA-PROPOSED-SB.md) · [MA-PROPOSED-SI · Physical lane margins](../microarchitecture/MA-PROPOSED-SI.md) · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md) · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md)

`PNR-ucie_adapter_wrap` · [Guide](../guide.md) · [Design status](../../index.html)

Bring up the link, check CRCs and replay transfers after errors.

**Original review note** · Repeat synthesis and routing after changes to the header and CRC input order.

Last ASAP7 stage · clock tree · [Open block history](../../index.html#pnr/ucie_adapter_wrap)

## 설계 기록 · ucie_adapter_wrap

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

UCIe adapter: CRC, repeat, start of the link

**기록 단계 · clock tree**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard | 60,426 | 16 | ≈ 1,066 | 44 slow edges; 9 of 4,476 output pins too slow with the wire of the neighbour |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 변경 영향 · 재검토

헤더 필드와 CRC 입력 순서가 변경되어 재합성·배선이 필요하다.

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/ucie](IP-hbf-ucie.md) | AXI 전송과 UCIe CRC·재시도 | partial | [blocked](V-hbf-ucie.md) |
| [ucie/971](IP-ucie-971.md) | 양단 단절 보고와 복구 | full | [pass](V-ucie-971.md) |
| [ucie/1064](IP-ucie-1064.md) | 기동 순서와 조기 요청 | full | [blocked](V-ucie-1064.md) |
| [ucie/995](IP-ucie-995.md) | Streaming·Format 6 협상 | full | [pass](V-ucie-995.md) |
| [ucie/999](IP-ucie-999.md) | 재훈련 중 세션 유지 | full | [pass](V-ucie-999.md) |
| [ucie/999_2](IP-ucie-999_2.md) | 플릿 재전송과 순서 보존 | full | [pass · 관찰](V-ucie-999_2.md) |
| [ucie/999_3](IP-ucie-999_3.md) | 저전력 L1·L2 | absent | [gap](V-ucie-999_3.md) |
| [ucie/1004](IP-ucie-1004.md) | 독립 협상과 무응답 처리 | full | [pass](V-ucie-1004.md) |
| [ucie/1012](IP-ucie-1012.md) | Link Capability 조회 | unknown | [gap](V-ucie-1012.md) |
| [ucie/1014](IP-ucie-1014.md) | 플릿 헤더와 CRC | full | [pass · 관찰](V-ucie-1014.md) |
| [need/admin_ucie](IP-hbf-admin_ucie.md) | UCIe 오류 카운터 | partial | [gap](V-hbf-admin_ucie.md) |

## 신규 조건 · not_run

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [UCIE-NEG](IP-UCIE-NEG.md) | Streaming과 Format 6의 양단 협상 | unassessed | [시험 예정](V-UCIE-NEG.md) |
| [UCIE-GATE](IP-UCIE-GATE.md) | 링크 기동과 첫 거래 경계 | unassessed | [차단](V-UCIE-GATE.md) |
| [UCIE-FORMAT](IP-UCIE-FORMAT.md) | Format 6 바이트 소유권 | unassessed | [시험 예정](V-UCIE-FORMAT.md) |
| [UCIE-AOU](IP-UCIE-AOU.md) | AoU HBF Profile 선택과 Sync | unassessed | [차단](V-UCIE-AOU.md) |
| [UCIE-AXI](IP-UCIE-AXI.md) | 다중 포트 AXI 식별과 크레딧 | unassessed | [차단](V-UCIE-AXI.md) |
| [UCIE-HDR](IP-UCIE-HDR.md) | 재시도 헤더와 NOP | unassessed | [시험 예정](V-UCIE-HDR.md) |
| [UCIE-CRC](IP-UCIE-CRC.md) | 두 구간 CRC와 비트 순서 | unassessed | [시험 예정](V-UCIE-CRC.md) |
| [UCIE-REPLAY](IP-UCIE-REPLAY.md) | ACK·NAK와 순번 순환 | unassessed | [시험 예정](V-UCIE-REPLAY.md) |
| [UCIE-LOSS](IP-UCIE-LOSS.md) | 무표시 유실·중복의 처리 계약 | unassessed | [차단](V-UCIE-LOSS.md) |
| [UCIE-VENDOR](IP-UCIE-VENDOR.md) | 전용 순번 확장의 격리 | unassessed | [조건부](V-UCIE-VENDOR.md) |
| [UCIE-STATE](IP-UCIE-STATE.md) | 재훈련과 세션 보존 | unassessed | [시험 예정](V-UCIE-STATE.md) |
| [UCIE-PM](IP-UCIE-PM.md) | L1·L2 진입과 거절 | unassessed | [조건부](V-UCIE-PM.md) |
| [UCIE-PARITY](IP-UCIE-PARITY.md) | 실시간 패리티 시험 | unassessed | [조건부](V-UCIE-PARITY.md) |
| [UCIE-RDI](IP-UCIE-RDI.md) | RDI 리셋·클록·데이터 전송 | unassessed | [시험 예정](V-UCIE-RDI.md) |
| [UCIE-FDI](IP-UCIE-FDI.md) | FDI 기동과 수신 활성화 | unassessed | [시험 예정](V-UCIE-FDI.md) |
| [UCIE-CANCEL](IP-UCIE-CANCEL.md) | 저지연 플릿의 수신 취소 | unassessed | [시험 예정](V-UCIE-CANCEL.md) |
| [UCIE-STALL](IP-UCIE-STALL.md) | Stall 요청·승인과 경계 | unassessed | [시험 예정](V-UCIE-STALL.md) |
| [UCIE-SBMSG](IP-UCIE-SBMSG.md) | 데이터 유무별 사이드밴드 메시지 | unassessed | [시험 예정](V-UCIE-SBMSG.md) |
| [UCIE-SBCREDIT](IP-UCIE-SBCREDIT.md) | 사이드밴드 진행·무결성 | unassessed | [시험 예정](V-UCIE-SBCREDIT.md) |
| [UCIE-BER](IP-UCIE-BER.md) | BER 경계와 재전송 능력 | unassessed | [차단](V-UCIE-BER.md) |
| [UCIE-GOLD](IP-UCIE-GOLD.md) | 독립 상대와 어댑터 준수 시험 | unassessed | [차단](V-UCIE-GOLD.md) |
| [UCIE-SCOPE](IP-UCIE-SCOPE.md) | 비채택 구성의 광고 차단 | unassessed | [시험 예정](V-UCIE-SCOPE.md) |
