# UCIe · SDD

[All domains](../SDD.md) · [판정 기준](../SDD-workflow.md)

The first path belongs to Knowledge Space. Concept to GDS allocations follow when linked. Linked files and historical runs are evidence for review. Approval is recorded separately.

## IP-UCIE-AOU

**[UCIE-AOU](../../index.html#sdd/UCIE-AOU) · Start the HBF profile with a Sync message**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-STREAM](../trace/SS-STREAM.md) → [IP-UCIE-AOU](../trace/IP-UCIE-AOU.md) → [V-UCIE-AOU](../trace/V-UCIE-AOU.md)

**Micro Architecture Planning** · [MA-PROPOSED-STREAM](../microarchitecture/MA-PROPOSED-STREAM.md#ip-ucie-aou) (proposed)

**요구사항** ProfileID 1, Rev 0, Opt 0의 합의와 초기 Sync를 확인한다. Basic Profile 0을 HBF로 보고하지 않는다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/link/hbf_link_cfg.sv`. ID·Rev·Opt를 각각 불일치시키고 초기 Sync를 누락·중복·지연한다. 정상 합의 뒤에만 AXI를 통과시킨다.

## IP-UCIE-AOUERR

**[UCIE-AOUERR](../../index.html#sdd/UCIE-AOUERR) · Agree on the HBF error message**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-STREAM](../trace/SS-STREAM.md) → [IP-UCIE-AOUERR](../trace/IP-UCIE-AOUERR.md) → [V-UCIE-AOUERR](../trace/V-UCIE-AOUERR.md)

**Micro Architecture Planning** · [MA-PROPOSED-STREAM](../microarchitecture/MA-PROPOSED-STREAM.md#ip-ucie-aouerr) (proposed)

**요구사항** HBF가 요구하는 Error 메시지의 인코딩과 전달·로그·거래 종료 조건을 확정한다. 미정 예약 코드를 임의 할당하지 않는다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/link/hbf_link_cfg.sv`. 상대방과 합의한 오류 벡터로 정상 응답과 오류 경로가 분리되고 거래가 한 번만 종료되는지 확인한다.

## IP-UCIE-AXI

**[UCIE-AXI](../../index.html#sdd/UCIE-AXI) · Preserve AXI identifiers and credits**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-STREAM](../trace/SS-STREAM.md) → [IP-UCIE-AXI](../trace/IP-UCIE-AXI.md) → [V-UCIE-AXI](../trace/V-UCIE-AXI.md)

**Micro Architecture Planning** · [MA-PROPOSED-STREAM](../microarchitecture/MA-PROPOSED-STREAM.md#ip-ucie-axi) (proposed)

**요구사항** AoU HBF 표의 해당 메시지마다 SYNC 8비트, USER 9비트, ID 14비트와 응답 포트를 보존하고 크레딧을 초과하지 않는다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/link/hbf_link_rx.sv`. 각 비트 단독 전환, 같은 ID의 다른 포트, 폭 변환, 읽기·쓰기 동시 역압과 크레딧 0을 섞어 손실·중복·음수 크레딧 0건을 확인한다.

## IP-UCIE-BER

**[UCIE-BER](../../index.html#sdd/UCIE-BER) · Measure the raw link error rate**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-SI](../trace/SS-SI.md) → [IP-UCIE-BER](../trace/IP-UCIE-BER.md) → [V-UCIE-BER](../trace/V-UCIE-BER.md)

**Micro Architecture Planning** · [MA-PROPOSED-SI](../microarchitecture/MA-PROPOSED-SI.md#ip-ucie-ber) (proposed)

**요구사항** UCIe-A 32 GT/s에서 표 5-32 원시 BER 한계 10⁻¹⁵를 적용한다. Format 6에서 Retry를 지원하고 합의 후 다음 링크 초기화 전까지 유지한다. 보호 능력이 없는 속도를 광고하지 않는다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_logphy.sv`. 재전송 지원·미지원과 오류율 조건을 교차하고 속도 광고를 대조한다. BER 보고에는 비트 수, 오류 수, 신뢰수준과 측정 조건이 필수다.

## IP-UCIE-BUMP

**[UCIE-BUMP](../../index.html#sdd/UCIE-BUMP) · Match the x64 bump map at both ends**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-SI](../trace/SS-SI.md) → [IP-UCIE-BUMP](../trace/IP-UCIE-BUMP.md) → [V-UCIE-BUMP](../trace/V-UCIE-BUMP.md)

**Micro Architecture Planning** · [MA-PROPOSED-SI](../microarchitecture/MA-PROPOSED-SI.md#ip-ucie-bump) (proposed)

**요구사항** 32 GT/s x64 모듈의 방향별 데이터·Valid·Clock·예비·측대역 범프와 전원 기준을 패키지 넷리스트에 대응시킨다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_logphy.sv`. 양단 net-to-bump 대조와 배선 추출로 미접속·쇼트·오정렬 0건과 표 5-17을 확인한다. 32 GT/s에서 L(fN) > −5 dB, XT(fN) < min(1.5 L(fN) − 19, −24) dB를 모두 만족한다.

## IP-UCIE-CANCEL

**[UCIE-CANCEL](../../index.html#sdd/UCIE-CANCEL) · Cancel a damaged flit before AXI sees it**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-IFACE](../trace/SS-IFACE.md) → [IP-UCIE-CANCEL](../trace/IP-UCIE-CANCEL.md) → [V-UCIE-CANCEL](../trace/V-UCIE-CANCEL.md)

**Micro Architecture Planning** · [MA-PROPOSED-IFACE](../microarchitecture/MA-PROPOSED-IFACE.md#ip-ucie-cancel) (proposed)

**요구사항** 첫 구간 또는 둘째 구간이 손상되면 취소된 데이터가 AXI에 정상 반영되지 않도록 한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter_rx.sv`. 각 구간의 마지막 바이트 및 CRC 오류를 역압과 교차한다. 취소 뒤 재전송한 올바른 데이터가 한 번만 완료되어야 한다.

## IP-UCIE-CLOCK

**[UCIE-CLOCK](../../index.html#sdd/UCIE-CLOCK) · Keep the first and last transfers intact**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-SI](../trace/SS-SI.md) → [IP-UCIE-CLOCK](../trace/IP-UCIE-CLOCK.md) → [V-UCIE-CLOCK](../trace/V-UCIE-CLOCK.md)

**Micro Architecture Planning** · [MA-PROPOSED-SI](../microarchitecture/MA-PROPOSED-SI.md#ip-ucie-clock) (proposed)

**요구사항** 허용 클록 모드별 게이팅과 재가동, 스큐·전원 잡음·Electrical Idle 전이를 점검한다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_logphy.sv`. 최악 전원·클록 조건에서 유휴 전후 첫/마지막 데이터와 Valid를 대조하고 선택한 표의 한계 위반을 기록한다.

## IP-UCIE-CRC

**[UCIE-CRC](../../index.html#sdd/UCIE-CRC) · Check both halves of each flit**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-CRC](../trace/IP-UCIE-CRC.md) → [V-UCIE-CRC](../trace/V-UCIE-CRC.md)

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY](../microarchitecture/MA-PROPOSED-REPLAY.md#ip-ucie-crc) (proposed)

**요구사항** 표준 경로는 각 구간의 126 B와 규격 패딩을 독립 계산한다. 프로젝트 전용 순번 패딩을 기본 경로에 사용하지 않는다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter_pkg.sv`. PDF 첨부 참조 회로로 1,008개 기저 벡터·영벡터·0~125 패턴을 양쪽에서 대조하고 CRC 위치별 오류가 데이터로 확정되지 않는지 확인한다.

## IP-UCIE-CSR

**[UCIE-CSR](../../index.html#sdd/UCIE-CSR) · Read link status before issuing a command**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-LINKFW](../trace/SS-LINKFW.md) → [IP-UCIE-CSR](../trace/IP-UCIE-CSR.md) → [V-UCIE-CSR](../trace/V-UCIE-CSR.md)

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW](../microarchitecture/MA-PROPOSED-LINKFW.md#ip-ucie-csr) (proposed)

**요구사항** FW는 채널 기준 0x8000의 연결 상태와 0x8004의 Ready·Down·Error, 전용 모드, busy, 응답을 분리해서 해석한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/link/npu_link_csr.sv`. 기동 직후, reset, retrain, 장애 시 스냅샷을 RTL과 비교한다. 연결 이전의 미유효 읽기나 이미 진행 중인 명령을 새 성공으로 판단하면 실패다.

## IP-UCIE-DISC

**[UCIE-DISC](../../index.html#sdd/UCIE-DISC) · Find out what the link actually supports**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-LINKFW](../trace/SS-LINKFW.md) → [IP-UCIE-DISC](../trace/IP-UCIE-DISC.md) → [V-UCIE-DISC](../trace/V-UCIE-DISC.md)

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW](../microarchitecture/MA-PROPOSED-LINKFW.md#ip-ucie-disc) (proposed)

**요구사항** FW는 Streaming 전용 주소 공간과 PCIe 열거를 구분한다. Link Capability의 지원 형식, 활성 형식과 양단 결과를 확인한다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/link/npu_link_csr.sv`. 발견 경로별 읽기 결과를 비교한다. 지원하지 않는 레지스터를 0이나 1의 고정 데이터만으로 성공 처리하지 않는다.

## IP-UCIE-ENUM

**[UCIE-ENUM](../../index.html#sdd/UCIE-ENUM) · Discover optional PCIe control paths safely**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-LINKFW](../trace/SS-LINKFW.md) → [IP-UCIE-ENUM](../trace/IP-UCIE-ENUM.md) → [V-UCIE-ENUM](../trace/V-UCIE-ENUM.md)

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW](../microarchitecture/MA-PROPOSED-LINKFW.md#ip-ucie-enum) (proposed)

**요구사항** PCIe 트리나 UEDT를 선택하면 해당 발견 정보, DVSEC 로케이터와 MSI 계열 인터럽트를 적용한 구성에서 검증한다.

**Knowledge Space 제안** conditional · 설계 기준선 미배정. 대상 `rtl/link/npu_link_csr.sv`. 발견된 베이스와 길이가 실제 블록에 대응하는지 확인한다. 미채택 경로에서 FW가 가상 주소에 쓰는 경우 실패다.

## IP-UCIE-FDI

**[UCIE-FDI](../../index.html#sdd/UCIE-FDI) · Wait for the protocol receiver to be ready**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-IFACE](../trace/SS-IFACE.md) → [IP-UCIE-FDI](../trace/IP-UCIE-FDI.md) → [V-UCIE-FDI](../trace/V-UCIE-FDI.md)

**Micro Architecture Planning** · [MA-PROPOSED-IFACE](../microarchitecture/MA-PROPOSED-IFACE.md#ip-ucie-fdi) (proposed)

**요구사항** FDI 준비와 Rx_active 요청·상태가 성립하기 전에 프로토콜 데이터가 수신 완료되지 않게 한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter.sv`. 프로토콜 준비를 지연시키며 wake와 클록 요청과 상태 전이를 순열 시험한다. 조기 수신·중복 거래 0건을 요구한다.

## IP-UCIE-FORMAT

**[UCIE-FORMAT](../../index.html#sdd/UCIE-FORMAT) · Keep every byte in its assigned position**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-STREAM](../trace/SS-STREAM.md) → [IP-UCIE-FORMAT](../trace/IP-UCIE-FORMAT.md) → [V-UCIE-FORMAT](../trace/V-UCIE-FORMAT.md)

**Micro Architecture Planning** · [MA-PROPOSED-STREAM](../microarchitecture/MA-PROPOSED-STREAM.md#ip-ucie-format) (proposed)

**요구사항** FDI 256 B를 두 128 B 구간으로 대조한다. 어댑터 헤더 2 B와 구간별 CRC 2 B씩을 제외한 250 B의 프로토콜 영역을 보존한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/link/hbf_link_tx.sv`. 0~255 위치를 하나씩 바꾸고 양방향 바이트 지도를 대조한다. 예약 비트·선택 바이트와 실제 AXI 유효량을 따로 센다.

## IP-UCIE-GATE

**[UCIE-GATE](../../index.html#sdd/UCIE-GATE) · Hold the first request until the link is ready**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-STREAM](../trace/SS-STREAM.md) → [IP-UCIE-GATE](../trace/IP-UCIE-GATE.md) → [V-UCIE-GATE](../trace/V-UCIE-GATE.md)

**Micro Architecture Planning** · [MA-PROPOSED-STREAM](../microarchitecture/MA-PROPOSED-STREAM.md#ip-ucie-gate) (proposed)

**요구사항** 사이드밴드, PHY 훈련, 어댑터 교환과 프로토콜 준비의 선후관계를 지킨다. 양쪽 준비가 끝나기 전 첫 요청을 소비하지 않는다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/link/hbf_link_cfg.sv`. 단계별 대기와 조기 요청을 삽입하고 준비 전 승인·무응답·중복 완료가 0건인지 추적한다.

## IP-UCIE-GOLD

**[UCIE-GOLD](../../index.html#sdd/UCIE-GOLD) · Test the adapter against an independent partner**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-COMPLY](../trace/SS-COMPLY.md) → [IP-UCIE-GOLD](../trace/IP-UCIE-GOLD.md) → [V-UCIE-GOLD](../trace/V-UCIE-GOLD.md)

**Micro Architecture Planning** · [MA-PROPOSED-COMPLY](../microarchitecture/MA-PROPOSED-COMPLY.md#ip-ucie-gold) (proposed)

**요구사항** DUT 설정과 독립 상대의 능력표를 고정하고 플릿·링크 상태·재전송 오류 주입 결과를 기록한다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter_wrap.sv`. 지원 형식에서 양방향 정상·오류·복구를 대조한다. HBF 프로토콜 자체는 별도 AoU 시험으로 판정한다.

## IP-UCIE-HDR

**[UCIE-HDR](../../index.html#sdd/UCIE-HDR) · Keep acknowledgements out of the flit type**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-HDR](../trace/IP-UCIE-HDR.md) → [V-UCIE-HDR](../trace/V-UCIE-HDR.md)

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY](../microarchitecture/MA-PROPOSED-REPLAY.md#ip-ucie-hdr) (proposed)

**요구사항** Retry 사용 시 표 3-5의 Streaming 식별자와 ACK/NAK, 순번, 예약 필드를 구분한다. 플릿 비트 13:12를 바꿔도 유형이 변하지 않아야 한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter_pkg.sv`. 순번 1~255와 세 헤더 조합을 반복하고 NOP·금지 인코딩·랩 경계도 별도 대조한다.

## IP-UCIE-LANE

**[UCIE-LANE](../../index.html#sdd/UCIE-LANE) · Put every byte back on the right lane**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-TRAIN](../trace/SS-TRAIN.md) → [IP-UCIE-LANE](../trace/IP-UCIE-LANE.md) → [V-UCIE-LANE](../trace/V-UCIE-LANE.md)

**Micro Architecture Planning** · [MA-PROPOSED-TRAIN](../microarchitecture/MA-PROPOSED-TRAIN.md#ip-ucie-lane) (proposed)

**요구사항** 양방향 x64에서 바이트 순서와 Valid 프레이밍을 보존하고 반전된 연결의 레인 순서를 복원한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_logphy_align.sv`. 각 바이트·레인의 단독 토글과 연속 플릿을 정상·반전 배선에 통과시킨다. 중복·순서 오류가 0건이어야 한다.

## IP-UCIE-LOG

**[UCIE-LOG](../../index.html#sdd/UCIE-LOG) · Save the cause before clearing an interrupt**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-LINKFW](../trace/SS-LINKFW.md) → [IP-UCIE-LOG](../trace/IP-UCIE-LOG.md) → [V-UCIE-LOG](../trace/V-UCIE-LOG.md)

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW](../microarchitecture/MA-PROPOSED-LINKFW.md#ip-ucie-log) (proposed)

**요구사항** 정정·미정정 상태, 마스크, 심각도, 헤더와 PHY 오류 원인을 지우기 전에 채널·시간과 함께 보존한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/link/npu_link_csr.sv`. 복수 오류·마스크·카운터 순환·재기동을 주입하고 누락·중복 IRQ와 기록 유실 상태를 비교한다. MMIO 영역별 지우기 규칙을 적용한다.

## IP-UCIE-LOSS

**[UCIE-LOSS](../../index.html#sdd/UCIE-LOSS) · Catch a missing or duplicated flit**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-LOSS](../trace/IP-UCIE-LOSS.md) → [V-UCIE-LOSS](../trace/V-UCIE-LOSS.md)

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY](../microarchitecture/MA-PROPOSED-REPLAY.md#ip-ucie-loss) (proposed)

**요구사항** PHY 오류 표시가 없는 전체 플릿 유실·중복을 주입할 때 잘못된 데이터를 정상 완료하지 않는다. 보장 경계와 누락 감지 주체를 명시한다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter_rx.sv`. 오류 표시 유무와 일반·전용 모드를 교차하고 원본 스트림과 FDI 완료를 대조한다. 오인도 0건 또는 거래 폐기와 명시적 오류가 필요하다.

## IP-UCIE-MGMT

**[UCIE-MGMT](../../index.html#sdd/UCIE-MGMT) · Advertise only the management features in use**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-LINKFW](../trace/SS-LINKFW.md) → [IP-UCIE-MGMT](../trace/IP-UCIE-MGMT.md) → [V-UCIE-MGMT](../trace/V-UCIE-MGMT.md)

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW](../microarchitecture/MA-PROPOSED-LINKFW.md#ip-ucie-mgmt) (proposed)

**요구사항** 관리 전송, MPM·MTP, UDA와 조기 FW 다운로드는 채택한 기능 목록을 별도로 광고한다. 미지원 메시지가 관리 상태를 바꾸지 않도록 한다.

**Knowledge Space 제안** conditional · 설계 기준선 미배정. 대상 `rtl/link/npu_link_csr.sv`. 상대 능력 유무, 관리 경로 설정 실패, 정상 데이터와 관리 트래픽 동시 전송을 시험하고 미지원 요청의 영향을 기록한다.

## IP-UCIE-NEG

**[UCIE-NEG](../../index.html#sdd/UCIE-NEG) · Agree on Streaming Format 6**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-STREAM](../trace/SS-STREAM.md) → [IP-UCIE-NEG](../trace/IP-UCIE-NEG.md) → [V-UCIE-NEG](../trace/V-UCIE-NEG.md)

**Micro Architecture Planning** · [MA-PROPOSED-STREAM](../microarchitecture/MA-PROPOSED-STREAM.md#ip-ucie-neg) (proposed)

**요구사항** 두 상대가 독립적으로 Streaming과 선택 바이트를 사용하는 256 B Format 6을 광고한다. 공통 형식이 없으면 거래를 열지 않는다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter_sb.sv`. 정상·일방 미지원·광고 순서 반전·무응답·중복 응답을 시험하고 양단 최종 형식과 실패 사유를 대조한다.

## IP-UCIE-PARITY

**[UCIE-PARITY](../../index.html#sdd/UCIE-PARITY) · Check optional parity testing under load**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-PARITY](../trace/IP-UCIE-PARITY.md) → [V-UCIE-PARITY](../trace/V-UCIE-PARITY.md)

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY](../microarchitecture/MA-PROPOSED-REPLAY.md#ip-ucie-parity) (proposed)

**요구사항** 가동 중 패리티 시험을 지원할 경우 양단의 설정 일치와 오류 로그를 확인한다. 미지원 요청은 정상 데이터 흐름을 깨지 않아야 한다.

**Knowledge Space 제안** conditional · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter_sb.sv`. 시험 켜기·끄기·상대 거절·오류 주입을 각각 실행하고 카운터와 유효 데이터의 일치를 확인한다.

## IP-UCIE-PHYTEST

**[UCIE-PHYTEST](../../index.html#sdd/UCIE-PHYTEST) · Run physical compliance tests on the chosen package**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-COMPLY](../trace/SS-COMPLY.md) → [IP-UCIE-PHYTEST](../trace/IP-UCIE-PHYTEST.md) → [V-UCIE-PHYTEST](../trace/V-UCIE-PHYTEST.md)

**Micro Architecture Planning** · [MA-PROPOSED-COMPLY](../microarchitecture/MA-PROPOSED-COMPLY.md#ip-ucie-phytest) (proposed)

**요구사항** 선택 패키지와 속도에서 PHY 시험 진입·패턴·오류 계수·종료를 독립 상대와 시험하고 정상 모드로 복구한다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_logphy.sv`. 속도·레인 조합별로 예상 주입 수와 계측값을 비교하고 시험 종료 후 첫 거래를 다시 확인한다.

## IP-UCIE-PM

**[UCIE-PM](../../index.html#sdd/UCIE-PM) · Handle requests to save power**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-PM](../trace/IP-UCIE-PM.md) → [V-UCIE-PM](../trace/V-UCIE-PM.md)

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY](../microarchitecture/MA-PROPOSED-REPLAY.md#ip-ucie-pm) (proposed)

**요구사항** 지원하지 않는 전력 상태를 광고하지 않는다. 요청에 대한 거절과 정상 Active 복귀, 지원 시 진입·복귀를 각각 확인한다.

**Knowledge Space 제안** conditional · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter_lsm.sv`. 상대 요청과 진행 거래를 교차한다. 교착·데이터 유실을 허용하지 않고 채택한 상태만 진입한다.

## IP-UCIE-POWER

**[UCIE-POWER](../../index.html#sdd/UCIE-POWER) · Distinguish throttling from emergency shutdown**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-LINKFW](../trace/SS-LINKFW.md) → [IP-UCIE-POWER](../trace/IP-UCIE-POWER.md) → [V-UCIE-POWER](../trace/V-UCIE-POWER.md)

**Micro Architecture Planning** · [MA-PROPOSED-LINKFW](../microarchitecture/MA-PROPOSED-LINKFW.md#ip-ucie-power) (proposed)

**요구사항** 관리 기능을 채택할 경우 Fast Throttle과 Emergency Shutdown을 구별하고 HBF 온도 제한·복구 정책과 연결한다.

**Knowledge Space 제안** conditional · 설계 기준선 미배정. 대상 `rtl/hbf/hbf_therm.sv`. 과열·센서 고장·중복 알림에서 제한·정지·로그 순서를 확인한다. 보호 중 잘못된 정상 완료가 없어야 한다.

## IP-UCIE-RDI

**[UCIE-RDI](../../index.html#sdd/UCIE-RDI) · Start transfers only when the PHY is ready**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-IFACE](../trace/SS-IFACE.md) → [IP-UCIE-RDI](../trace/IP-UCIE-RDI.md) → [V-UCIE-RDI](../trace/V-UCIE-RDI.md)

**Micro Architecture Planning** · [MA-PROPOSED-IFACE](../microarchitecture/MA-PROPOSED-IFACE.md#ip-ucie-rdi) (proposed)

**요구사항** PHY 준비와 RDI 상태 전이 이후에만 메인밴드 전송을 승인한다. 클록 게이트 해제와 유효 신호의 순서를 보장한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter.sv`. 리셋 위상, wake와 클록 요청·승인 지연, 데이터 준비와 상태 변화를 교차하고 승인 경계마다 한 번만 전송되는지 대조한다.

## IP-UCIE-RECAL

**[UCIE-RECAL](../../index.html#sdd/UCIE-RECAL) · Keep traffic safe during recalibration**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-TRAIN](../trace/SS-TRAIN.md) → [IP-UCIE-RECAL](../trace/IP-UCIE-RECAL.md) → [V-UCIE-RECAL](../trace/V-UCIE-RECAL.md)

**Micro Architecture Planning** · [MA-PROPOSED-TRAIN](../microarchitecture/MA-PROPOSED-TRAIN.md#ip-ucie-recal) (proposed)

**요구사항** 재보정 기능을 사용할 경우 훈련과 트래픽 정지의 순서를 정의하고 실패 시 재훈련 또는 오류 격리를 수행한다.

**Knowledge Space 제안** conditional · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_logphy_ltsm.sv`. 온도·전압 변화 중 재보정 요청과 거래를 교차한다. 이전 거래 누출, 조기 Active, 영구 정지가 없어야 한다.

## IP-UCIE-REPAIR

**[UCIE-REPAIR](../../index.html#sdd/UCIE-REPAIR) · Agree on the replacement lanes**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-TRAIN](../trace/SS-TRAIN.md) → [IP-UCIE-REPAIR](../trace/IP-UCIE-REPAIR.md) → [V-UCIE-REPAIR](../trace/V-UCIE-REPAIR.md)

**Micro Architecture Planning** · [MA-PROPOSED-TRAIN](../microarchitecture/MA-PROPOSED-TRAIN.md#ip-ucie-repair) (proposed)

**요구사항** 양단 파라미터가 일치해야 한다. 데이터·Clock·Track·Valid 수리와 물리 반전을 반영한 매핑을 양단에서 대조한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_logphy_ltsm.sv`. 단일·이중 결함, 반전과 예비 초과를 주입한다. 수리 범위 내 전수 패턴 일치, 범위 초과 시 오류 보고를 확인한다.

## IP-UCIE-REPLAY

**[UCIE-REPLAY](../../index.html#sdd/UCIE-REPLAY) · Replay each flit once, even at rollover**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-REPLAY](../trace/IP-UCIE-REPLAY.md) → [V-UCIE-REPLAY](../trace/V-UCIE-REPLAY.md)

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY](../microarchitecture/MA-PROPOSED-REPLAY.md#ip-ucie-replay) (proposed)

**요구사항** 프로젝트의 순번 1~255와 미확인 최대 127개 경계에서 재전송 데이터를 유지한다. 선택적 NAK를 사용하지 않는다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter_tx.sv`. 254→255→1 순환, 지연 ACK, NAK, 버퍼 포화와 반복 중 재훈련을 섞는다. 미확인 슬롯 덮어쓰기와 순서 역전은 0건이다.

## IP-UCIE-SBCREDIT

**[UCIE-SBCREDIT](../../index.html#sdd/UCIE-SBCREDIT) · Keep sideband traffic moving**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-SB](../trace/SS-SB.md) → [IP-UCIE-SBCREDIT](../trace/IP-UCIE-SBCREDIT.md) → [V-UCIE-SBCREDIT](../trace/V-UCIE-SBCREDIT.md)

**Micro Architecture Planning** · [MA-PROPOSED-SB](../microarchitecture/MA-PROPOSED-SB.md#ip-ucie-sbcredit) (proposed)

**요구사항** FDI·RDI와 다이 사이 각 구간의 흐름 제어, 무결성 확인, 요청과 응답의 진행 조건을 분리해 검사한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/hbf/hbf_sbreg_host.sv`. 크레딧 고갈·상대 정지·오류 응답 후 재개를 주입한다. 음수 크레딧·응답 누락·영구 대기가 없어야 한다.

## IP-UCIE-SBINIT

**[UCIE-SBINIT](../../index.html#sdd/UCIE-SBINIT) · Start the sideband before the main link**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-TRAIN](../trace/SS-TRAIN.md) → [IP-UCIE-SBINIT](../trace/IP-UCIE-SBINIT.md) → [V-UCIE-SBINIT](../trace/V-UCIE-SBINIT.md)

**Micro Architecture Planning** · [MA-PROPOSED-TRAIN](../microarchitecture/MA-PROPOSED-TRAIN.md#ip-ucie-sbinit) (proposed)

**요구사항** RESET과 SBINIT의 응답·재요청·시간 한도를 확인한 뒤 MBINIT에 진입한다. 실패한 채널은 Ready로 노출하지 않는다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_logphy_ltsm.sv`. 상대 기동 지연, 응답 유실과 영구 단절을 주입하고 제한 시간 안에 복구 또는 TRAINERROR를 확인한다.

## IP-UCIE-SBMSG

**[UCIE-SBMSG](../../index.html#sdd/UCIE-SBMSG) · Reject malformed sideband messages**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-SB](../trace/SS-SB.md) → [IP-UCIE-SBMSG](../trace/IP-UCIE-SBMSG.md) → [V-UCIE-SBMSG](../trace/V-UCIE-SBMSG.md)

**Micro Architecture Planning** · [MA-PROPOSED-SB](../microarchitecture/MA-PROPOSED-SB.md#ip-ucie-sbmsg) (proposed)

**요구사항** 초기화·협상·관리 메시지의 opcode·길이·송수신자와 응답을 패킷 종류별로 검증한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter_sb.sv`. 지원·미지원 opcode, 길이 오류, 중복 응답을 주입하고 손상 패킷이 CSR과 상태를 변경하지 않음을 확인한다.

## IP-UCIE-SBPHY

**[UCIE-SBPHY](../../index.html#sdd/UCIE-SBPHY) · Measure the sideband at the receiver**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-SI](../trace/SS-SI.md) → [IP-UCIE-SBPHY](../trace/IP-UCIE-SBPHY.md) → [V-UCIE-SBPHY](../trace/V-UCIE-SBPHY.md)

**Micro Architecture Planning** · [MA-PROPOSED-SI](../microarchitecture/MA-PROPOSED-SI.md#ip-ucie-sbphy) (proposed)

**요구사항** 메인밴드 정지 중에도 지원되는 상태에서 측대역을 유지한다. 전기 파라미터와 채택한 오픈드레인 신호를 분리 검증한다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_sideband_tx.sv`. 800 MT/s SDR에서 수신 클록 하강 에지 기준 setup·hold 각각 최소 200 ps와 주 클록 정지 중 지원 명령 완료를 대조한다. 허용 범위 밖이면 기동하지 않는다.

## IP-UCIE-SBREG

**[UCIE-SBREG](../../index.html#sdd/UCIE-SBREG) · Match each sideband reply to its request**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-SB](../trace/SS-SB.md) → [IP-UCIE-SBREG](../trace/IP-UCIE-SBREG.md) → [V-UCIE-SBREG](../trace/V-UCIE-SBREG.md)

**Micro Architecture Planning** · [MA-PROPOSED-SB](../microarchitecture/MA-PROPOSED-SB.md#ip-ucie-sbreg) (proposed)

**요구사항** 주소 공간, 32·64비트 폭과 읽기·쓰기를 보존한다. 응답 상태와 요청을 대응시키고 busy 중 두 번째 요청을 발행하지 않는다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/link/npu_link_csr.sv`. FW에서 0x8010 요청과 0x8004 상태, 0x8008·0x800C 데이터를 대조한다. 비정렬·미지원·지연 완료와 재시도를 검증한다.

## IP-UCIE-SCOPE

**[UCIE-SCOPE](../../index.html#sdd/UCIE-SCOPE) · Decline configurations this design does not support**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-COMPLY](../trace/SS-COMPLY.md) → [IP-UCIE-SCOPE](../trace/IP-UCIE-SCOPE.md) → [V-UCIE-SCOPE](../trace/V-UCIE-SCOPE.md)

**Micro Architecture Planning** · [MA-PROPOSED-COMPLY](../microarchitecture/MA-PROPOSED-COMPLY.md#ip-ucie-scope) (proposed)

**요구사항** 단일 x64 HBF 구성에서 멀티모듈·리타이머·별도 프로토콜·UCIe-3D·AIB를 암묵적으로 지원하지 않는다. 새 기능은 별도 프로파일에서 검토한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter_sb.sv`. x32 전용 상대, PCIe·CXL.io DLLP 등 비채택 조합을 제시한다. 허위 광고·합의·잘못된 트래픽 개시가 0건인지 확인한다.

## IP-UCIE-STALL

**[UCIE-STALL](../../index.html#sdd/UCIE-STALL) · Pause transfers at a clean boundary**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-IFACE](../trace/SS-IFACE.md) → [IP-UCIE-STALL](../trace/IP-UCIE-STALL.md) → [V-UCIE-STALL](../trace/V-UCIE-STALL.md)

**Micro Architecture Planning** · [MA-PROPOSED-IFACE](../microarchitecture/MA-PROPOSED-IFACE.md#ip-ucie-stall) (proposed)

**요구사항** FDI·RDI, 모드·목적 상태별로 허용된 Stallreq/Ack 순서를 적용한다. 승인 중 lp_valid와 lp_irdy는 비활성으로 유지한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter.sv`. 요청·승인 상승/하강 순서, clean boundary와 리셋 교차를 assertion으로 검사한다. 조합 경로를 배선 후에도 확인한다.

## IP-UCIE-STATE

**[UCIE-STATE](../../index.html#sdd/UCIE-STATE) · Keep outstanding requests safe during retraining**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-STATE](../trace/IP-UCIE-STATE.md) → [V-UCIE-STATE](../trace/V-UCIE-STATE.md)

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY](../microarchitecture/MA-PROPOSED-REPLAY.md#ip-ucie-state) (proposed)

**요구사항** 재훈련 시 거래와 재전송 상태를 보존하고, 실제 링크 실패 시 정상 완료를 중지한 뒤 양단에 원인을 알린다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter_lsm.sv`. 어댑터·PHY·상대·속도 변경의 Retrain 요청을 교차하고 LinkError·LinkReset·Disabled 처리를 대조한다. 거래의 단일 완료 또는 명시적 실패, 복구 후 옛 응답 차단을 확인한다.

## IP-UCIE-TOP

**[UCIE-TOP](../../index.html#sdd/UCIE-TOP) · Keep one link independent of the next**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-STREAM](../trace/SS-STREAM.md) → [IP-UCIE-TOP](../trace/IP-UCIE-TOP.md) → [V-UCIE-TOP](../trace/V-UCIE-TOP.md)

**Micro Architecture Planning** · [MA-PROPOSED-STREAM](../microarchitecture/MA-PROPOSED-STREAM.md#ip-ucie-top) (proposed)

**요구사항** HBF 채널마다 x64 모듈 하나와 FDI·RDI 한 쌍을 배정한다. 다른 채널 기동이나 실패에 의존하지 않는다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/link/hbf_link_cfg.sv`. 16채널에서 한 채널씩 지연·리셋한다. 정상 채널의 거래가 계속되고 응답 교차가 0건인지 확인한다.

## IP-UCIE-TRAIN

**[UCIE-TRAIN](../../index.html#sdd/UCIE-TRAIN) · Agree on signal timing and link speed**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-TRAIN](../trace/SS-TRAIN.md) → [IP-UCIE-TRAIN](../trace/IP-UCIE-TRAIN.md) → [V-UCIE-TRAIN](../trace/V-UCIE-TRAIN.md)

**Micro Architecture Planning** · [MA-PROPOSED-TRAIN](../microarchitecture/MA-PROPOSED-TRAIN.md#ip-ucie-train) (proposed)

**요구사항** MBTRAIN에서 훈련 패턴, Vref, 타이밍 중심, deskew와 허용 속도를 확인한 뒤 LINKINIT과 ACTIVE로 진행한다.

**Knowledge Space 제안** planned · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_logphy_ltsm.sv`. Tx·Rx 주도 점검 및 눈 폭 스윕, 각 훈련 단계의 성공·거부·시간 초과를 주입한다. 최종 속도 불일치 및 훈련 실패 상태에서 Active 진입이 0건이어야 한다.

## IP-UCIE-TXRX

**[UCIE-TXRX](../../index.html#sdd/UCIE-TXRX) · Measure signal margin at 32 GT/s**

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-SI](../trace/SS-SI.md) → [IP-UCIE-TXRX](../trace/IP-UCIE-TXRX.md) → [V-UCIE-TXRX](../trace/V-UCIE-TXRX.md)

**Micro Architecture Planning** · [MA-PROPOSED-SI](../microarchitecture/MA-PROPOSED-SI.md#ip-ucie-txrx) (proposed)

**요구사항** 32 GT/s 속도 행에 맞는 Tx·Rx·종단·등화 한계를 PVT 코너별로 적용한다. 48·64 GT/s 설정을 겸용하지 않는다.

**Knowledge Space 제안** blocked · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_logphy.sv`. 추출 채널과 실측 파형에서 각 레인의 전압·타이밍·아이 여유를 보고한다. 표 5-15의 최소 Tx 스윙·등화 조건에서 40 mV × 0.65 UI 마스크 위반은 0건이어야 한다.

## IP-UCIE-VENDOR

**[UCIE-VENDOR](../../index.html#sdd/UCIE-VENDOR) · Use the private retry extension only by agreement**

[ARD-09](../trace/ARD-09.md) → [SOC-09](../trace/SOC-09.md) → [SS-REPLAY](../trace/SS-REPLAY.md) → [IP-UCIE-VENDOR](../trace/IP-UCIE-VENDOR.md) → [V-UCIE-VENDOR](../trace/V-UCIE-VENDOR.md)

**Micro Architecture Planning** · [MA-PROPOSED-REPLAY](../microarchitecture/MA-PROPOSED-REPLAY.md#ip-ucie-vendor) (proposed)

**요구사항** 양단이 동일한 확장을 확인한 경우에만 두 패딩 바이트의 순번 방식을 사용한다. 초기화마다 전용 상태를 무효화한다.

**Knowledge Space 제안** conditional · 설계 기준선 미배정. 대상 `rtl/ucie/ucie_adapter_sb.sv`. 신·구·미지원 상대 조합에서 표준 모드 복귀와 오류 해석을 대조한다. 구버전과의 혼용으로 잘못된 완료가 발생하면 실패다.

## IP-ucie-1004

**[ucie/1004](../../index.html#sdd/ucie/1004) · Handle a link partner that does not respond**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-1004](../trace/IP-ucie-1004.md) → [V-ucie-1004](../trace/V-ucie-1004.md)

**Micro Architecture Planning** · [MA-LINK-STATE](../microarchitecture/MA-LINK-STATE.md#ip-ucie-1004) (primary)

**요구사항** 양쪽에서 독립 협상을 시작하고 손실·손상 메시지는 재시도하며 완전 무응답은 제한 시간 내 LinkError로 종료한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-STATE` UCIe 상태 제어 → `ucie/1004`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. 각 링크의 협상·절전·재훈련·기동 실패를 독립적으로 처리한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 4건

- implementation · [rtl/ucie/ucie_adapter_lsm.sv L168](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L168)
- implementation · [rtl/ucie/ucie_adapter_lsm.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L170)
- evidence · [ontology/mapping/mapwork/ac/runs/func.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json)

**세부 수용 조건** 1/1 통과

- `clause/ucie_1004` · **pass** · Both sides exchange their parameters independently; lost messages are repeated, and no answer at all ends in a link error.

**다음 조치 · 담당 제안 UCIe 상태 제어** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-ucie-1012

**[ucie/1012](../../index.html#sdd/ucie/1012) · Read the link capabilities**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-1012](../trace/IP-ucie-1012.md) → [V-ucie-1012](../trace/V-ucie-1012.md)

**Micro Architecture Planning** · [MA-LINK-STATE](../microarchitecture/MA-LINK-STATE.md#ip-ucie-1012) (primary)

**요구사항** 링크 구성 레지스터의 Format 6 지원 비트를 실제 호스트 경로로 읽어 광고값과 일치시킨다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-STATE` UCIe 상태 제어 → `ucie/1012`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. 각 링크의 협상·절전·재훈련·기동 실패를 독립적으로 처리한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/ucie/ucie_adapter_pkg.sv L181](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_pkg.sv#L181)

**세부 수용 조건** 0/1 통과

- `clause/ucie_1012` · **gap** · The bits for flit format 6 can be read in the UCIe Link Capability register.

**다음 조치 · 담당 제안 UCIe 상태 제어** 링크 구성 레지스터의 Format 6 지원 비트를 실제 호스트 경로로 읽어 광고값과 일치시킨다.

## IP-ucie-1014

**[ucie/1014](../../index.html#sdd/ucie/1014) · Protect the flit header and both CRCs**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-1014](../trace/IP-ucie-1014.md) → [V-ucie-1014](../trace/V-ucie-1014.md)

**Micro Architecture Planning** · [MA-LINK-DATA](../microarchitecture/MA-LINK-DATA.md#ip-ucie-1014) (primary)

**요구사항** 두 128 B 구간의 CRC와 헤더를 독립 계산해 비교한다. 정상 입력은 보존되고 각 비트 오류가 검출돼야 한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-DATA` UCIe 데이터 전송 → `ucie/1014`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. CRC·재전송·흐름 제어를 적용해 요청과 응답의 짝을 보존한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 3건

- implementation · [rtl/ucie/ucie_adapter_rx.sv L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_rx.sv#L76)
- implementation · [rtl/ucie/ucie_adapter_tx.sv L205](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_tx.sv#L205)
- evidence · [ontology/mapping/mapwork/ac/runs/func.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json)

**세부 수용 조건** 1/1 통과

- `clause/ucie_1014` · **pass** · The adapter fills in the header and a CRC for each 128 bytes; the protocol layer gets its flit unchanged.

**다음 조치 · 담당 제안 UCIe 데이터 전송** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-ucie-1064

**[ucie/1064](../../index.html#sdd/ucie/1064) · Wait until both ends are ready**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-1064](../trace/IP-ucie-1064.md) → [V-ucie-1064](../trace/V-ucie-1064.md)

**Micro Architecture Planning** · [MA-LINK-STATE](../microarchitecture/MA-LINK-STATE.md#ip-ucie-1064) (primary) · [MA-START](../microarchitecture/MA-START.md#ip-ucie-1064) (shared)

**요구사항** 양단 기동 순서를 바꾸어 준비 전 전송이 없고 선행 요청이 유실되지 않음을 확인한다. 지정된 재현 시험 전부로 결함을 닫는다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-STATE` UCIe 상태 제어 → `ucie/1064`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. 각 링크의 협상·절전·재훈련·기동 실패를 독립적으로 처리한다.

**Concept to GDS · shared** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-START` 기동·리셋 → `ucie/1064`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 코어 초기화와 링크 READY를 구분하고 재설정 범위를 격리한다.

**구현** full · **검증** blocked · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/link/hbf_link_cfg.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L132)
- implementation · [rtl/ucie/ucie_adapter_lsm.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L196)
- evidence · [ontology/mapping/mapwork/ac/runs/link.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json)

**연결된 결함** finding/own.1

**FW** flash · `python3 tools/context.py ucie/1064 --full`

- `LINK_CTL` · 0x30108000 · RW · 로컬 어댑터와 링크의 리셋 제어다. 동작 중인 작업과 양단 리셋 의존성을 먼저 확인한다.

**세부 수용 조건** 0/1 통과

- `clause/ucie_1064` · **blocked** · The link comes up in stages: nothing is sent before both sides are active, early requests wait and are not lost.

**다음 조치 · 담당 제안 UCIe 상태 제어** finding/own.1 · tb/hbf_die/test_die_link.py::test_link_start in run.py stack / tb/hbf_die/test_die_link.py::test_link_start in run.py npu 해소 후 관련 조건을 다시 판정한다.

## IP-ucie-1314

**[ucie/1314](../../index.html#sdd/ucie/1314) · Return AXI responses to the right requester**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-1314](../trace/IP-ucie-1314.md) → [V-ucie-1314](../trace/V-ucie-1314.md)

**Micro Architecture Planning** · [MA-LINK-DATA](../microarchitecture/MA-LINK-DATA.md#ip-ucie-1314) (primary) · [MA-ID](../microarchitecture/MA-ID.md#ip-ucie-1314) (shared)

**요구사항** 읽기와 쓰기 모두에서 ID, USER, 상태 및 마지막 beat를 송수신 대조한다. 같은 하위 ID의 동시 요청과 오류 응답을 포함한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-DATA` UCIe 데이터 전송 → `ucie/1314`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. CRC·재전송·흐름 제어를 적용해 요청과 응답의 짝을 보존한다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-ORDER` 읽기·쓰기 일관성 → `SS-ID` 거래 ID 관리 → `ucie/1314`

선행 쓰기가 끝난 뒤의 읽기는 새 값을 보고, 늦은 응답이 다른 요청에 귀속되지 않아야 한다. 늦은 응답과 스텝 경계에서 다시 할당한 ID가 섞이지 않게 한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 4건

- implementation · [rtl/link/hbf_link_core.sv L157](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L157)
- implementation · [rtl/link/hbf_link_rx.sv L187](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_rx.sv#L187)
- implementation · [rtl/link/hbf_link_tx.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_tx.sv#L118)
- evidence · [ontology/mapping/mapwork/ac/runs/link.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json)

- R01 · Read · AXI ID와 상태·마지막 비트를 원 요청에 돌려준다. (pass)

**세부 수용 조건** 1/1 통과

- `clause/ucie_1314` · **pass** · Every AXI command is answered with its own ID, user bits, status and last beat.

**다음 조치 · 담당 제안 UCIe 데이터 전송** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-ucie-3357

**[ucie/3357](../../index.html#sdd/ucie/3357) · Track flow control per channel**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-3357](../trace/IP-ucie-3357.md) → [V-ucie-3357](../trace/V-ucie-3357.md)

**Micro Architecture Planning** · [MA-LINK-DATA](../microarchitecture/MA-LINK-DATA.md#ip-ucie-3357) (primary)

**요구사항** AR·R·AW·W·B 각각에 정지를 주어 다른 채널·포트가 진행함을 확인한다. 크레딧 없는 전송은 0건이어야 한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-DATA` UCIe 데이터 전송 → `ucie/3357`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. CRC·재전송·흐름 제어를 적용해 요청과 응답의 짝을 보존한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 6건

- implementation · [rtl/link/hbf_link_give.sv L46](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_give.sv#L46)
- implementation · [rtl/link/hbf_link_give.sv L64](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_give.sv#L64)
- evidence · [ontology/mapping/mapwork/ac/runs/link.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json)

**세부 수용 조건** 1/1 통과

- `clause/ucie_3357` · **pass** · Each AXI channel of each port has its own flow control: a blocked one does not stop the others, nothing is sent without credit.

**다음 조치 · 담당 제안 UCIe 데이터 전송** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-ucie-3360

**[ucie/3360](../../index.html#sdd/ucie/3360) · Preserve data across host bus widths**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-3360](../trace/IP-ucie-3360.md) → [V-ucie-3360](../trace/V-ucie-3360.md)

**Micro Architecture Planning** · [MA-LINK-DATA](../microarchitecture/MA-LINK-DATA.md#ip-ucie-3360) (primary)

**요구사항** 512비트 외의 호스트 폭으로 연결하여 버스트 주소·길이, 데이터 및 마지막 전송을 양방향으로 보존한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-DATA` UCIe 데이터 전송 → `ucie/3360`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. CRC·재전송·흐름 제어를 적용해 요청과 응답의 짝을 보존한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/link/hbf_link_dev.sv L42](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_dev.sv#L42)
- implementation · [rtl/link/hbf_link_dev.sv L54](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_dev.sv#L54)

**세부 수용 조건** 0/1 통과

- `clause/ucie_3360` · **gap** · Hosts with other AXI data widths than 512 bits can be connected.

**다음 조치 · 담당 제안 UCIe 데이터 전송** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 데이터 포트가 512비트로 고정돼 있다. 다른 폭의 호스트 변환기가 확인되지 않았다.

## IP-ucie-3366.1

**[ucie/3366.1](../../index.html#sdd/ucie/3366.1) · Exchange the first HBF Sync message**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-3366.1](../trace/IP-ucie-3366.1.md) → [V-ucie-3366.1](../trace/V-ucie-3366.1.md)

**Micro Architecture Planning** · [MA-PROFILE](../microarchitecture/MA-PROFILE.md#ip-ucie-3366.1) (primary)

**요구사항** HBF Profile 독립 상대와 협상하고 첫 Sync 메시지의 인코딩, 수신 처리, 누락 시 동작을 확인한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-PROFILE` HBF 링크 프로파일 → `ucie/3366.1`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. 동기화·오류 메시지와 ID·USER 폭을 HBF 설정에 맞게 전달한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/link/hbf_link_cfg.sv L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L129)
- implementation · [rtl/link/hbf_link_core.sv L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L10)

**세부 수용 조건** 0/1 통과

- `HBF07.p078.b10.s01` · **gap** · The AXI layer supports the HBF profile of AoU 0.8: sync message, 8-bit SYNC field, 9 USER bits, 14-bit ID, error message.

**다음 조치 · 담당 제안 HBF 링크 프로파일** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. Basic Profile 이외의 상대에서는 준비가 차단된다.

## IP-ucie-3366.2

**[ucie/3366.2](../../index.html#sdd/ucie/3366.2) · Keep all eight SYNC bits intact**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-3366.2](../trace/IP-ucie-3366.2.md) → [V-ucie-3366.2](../trace/V-ucie-3366.2.md)

**Micro Architecture Planning** · [MA-PROFILE](../microarchitecture/MA-PROFILE.md#ip-ucie-3366.2) (primary)

**요구사항** AoU 0.8 부록 D에서 요구하는 거래에 8비트 SYNC가 지정 위치와 값으로 들어가고 예외 거래에는 없어야 한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-PROFILE` HBF 링크 프로파일 → `ucie/3366.2`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. 동기화·오류 메시지와 ID·USER 폭을 HBF 설정에 맞게 전달한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/link/hbf_link_cfg.sv L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L129)
- implementation · [rtl/link/hbf_link_core.sv L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L10)

**세부 수용 조건** 0/1 통과

- `HBF07.p078.b11.s01` · **gap** · The AXI layer supports the HBF profile of AoU 0.8: sync message, 8-bit SYNC field, 9 USER bits, 14-bit ID, error message.

**다음 조치 · 담당 제안 HBF 링크 프로파일** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 표준 HBF 8비트 SYNC 필드를 내보내는 메시지 경로가 확인되지 않았다.

## IP-ucie-3366.3

**[ucie/3366.3](../../index.html#sdd/ucie/3366.3) · Carry all nine USER bits**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-3366.3](../trace/IP-ucie-3366.3.md) → [V-ucie-3366.3](../trace/V-ucie-3366.3.md)

**Micro Architecture Planning** · [MA-PROFILE](../microarchitecture/MA-PROFILE.md#ip-ucie-3366.3) (primary)

**요구사항** 표준 상대방이 9비트 USER의 각 비트를 정확한 위치에서 수신하고 양방향으로 보존해야 한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-PROFILE` HBF 링크 프로파일 → `ucie/3366.3`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. 동기화·오류 메시지와 ID·USER 폭을 HBF 설정에 맞게 전달한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/link/hbf_link_core.sv L126](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L126)
- implementation · [rtl/link/hbf_link_tx.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_tx.sv#L118)

**세부 수용 조건** 0/1 통과

- `HBF07.p078.b12.s01` · **gap** · The AXI layer supports the HBF profile of AoU 0.8: sync message, 8-bit SYNC field, 9 USER bits, 14-bit ID, error message.

**다음 조치 · 담당 제안 HBF 링크 프로파일** 9비트 USER는 내부 FLEX에 넣는다. 표준 HBF Profile 필드에 대한 상호운용 근거가 없다. 보완 후 지정 조건을 재검증한다.

## IP-ucie-3366.4

**[ucie/3366.4](../../index.html#sdd/ucie/3366.4) · Preserve the full 14-bit transaction ID**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-3366.4](../trace/IP-ucie-3366.4.md) → [V-ucie-3366.4](../trace/V-ucie-3366.4.md)

**Micro Architecture Planning** · [MA-PROFILE](../microarchitecture/MA-PROFILE.md#ip-ucie-3366.4) (primary)

**요구사항** 표준 상대방과 하위 10비트가 같은 16가지 상위 ID를 교차하여 14비트 ID 보존과 응답 귀속을 확인한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-PROFILE` HBF 링크 프로파일 → `ucie/3366.4`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. 동기화·오류 메시지와 ID·USER 폭을 HBF 설정에 맞게 전달한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/link/hbf_link_core.sv L123](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L123)
- implementation · [rtl/link/hbf_link_core.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L160)

**세부 수용 조건** 0/1 통과

- `HBF07.p078.b13.s01` · **gap** · The AXI layer supports the HBF profile of AoU 0.8: sync message, 8-bit SYNC field, 9 USER bits, 14-bit ID, error message.

**다음 조치 · 담당 제안 HBF 링크 프로파일** 기본 10비트 ID와 FLEX 상위 4비트를 합친 내부 형식이다. 보완 후 지정 조건을 재검증한다.

## IP-ucie-3366.5

**[ucie/3366.5](../../index.html#sdd/ucie/3366.5) · Agree on how to signal a link error**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-3366.5](../trace/IP-ucie-3366.5.md) → [V-ucie-3366.5](../trace/V-ucie-3366.5.md)

**Micro Architecture Planning** · [MA-PROFILE](../microarchitecture/MA-PROFILE.md#ip-ucie-3366.5) (primary)

**요구사항** 규격의 프로토콜 오류를 주입하고 상대방이 Error 메시지를 정확하게 해석하여 규정된 후속 조치를 수행해야 한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-PROFILE` HBF 링크 프로파일 → `ucie/3366.5`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. 동기화·오류 메시지와 ID·USER 폭을 HBF 설정에 맞게 전달한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/link/hbf_link_core.sv L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L10)
- implementation · [rtl/link/hbf_link_core.sv L193](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L193)

**세부 수용 조건** 0/1 통과

- `HBF07.p078.b14.s01` · **gap** · The AXI layer supports the HBF profile of AoU 0.8: sync message, 8-bit SYNC field, 9 USER bits, 14-bit ID, error message.

**다음 조치 · 담당 제안 HBF 링크 프로파일** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 내부 link_error 신호만으로 상대방의 HBF Error 메시지 수신을 충족할 수 없다.

## IP-ucie-971

**[ucie/971](../../index.html#sdd/ucie/971) · Recover when either end of the link disconnects**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-971](../trace/IP-ucie-971.md) → [V-ucie-971](../trace/V-ucie-971.md)

**Micro Architecture Planning** · [MA-LINK-STATE](../microarchitecture/MA-LINK-STATE.md#ip-ucie-971) (primary) · [MA-FAULT](../microarchitecture/MA-FAULT.md#ip-ucie-971) (shared)

**요구사항** 링크 강제 단절 시 양쪽에 오류가 유지되고 리셋 후 이전 세션의 데이터·응답 없이 복귀해야 한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-STATE` UCIe 상태 제어 → `ucie/971`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. 각 링크의 협상·절전·재훈련·기동 실패를 독립적으로 처리한다.

**Concept to GDS · shared** `ARD-CONTROL` 제어와 장애 처리 → `SOC-RECOVER` 전송 장애 처리 → `SS-FAULT` 패키지 장애 복구 → `ucie/971`

링크 또는 플래시 경로를 잃으면 영향 범위를 식별하고 부분 데이터를 숨긴 채 재실행하거나 실패를 보고한다. 스택·채널별 오류와 부분 복사를 검출하고 요청을 단 한 번 종료한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 6건

- implementation · [rtl/link/hbf_link_cfg.sv L140](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L140)
- implementation · [rtl/ucie/ucie_adapter_lsm.sv L119](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L119)
- evidence · [ontology/mapping/mapwork/ac/runs/func.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json)
- evidence · [ontology/mapping/mapwork/ac/runs/link.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json)

**FW** fault · `python3 tools/context.py ucie/971 --full`

- `LINK_STATUS` · 0x30108004 · RO · 발행 전 [18:16]이 1인지 확인한다. 사이드밴드 busy와 이전 응답 상태는 별도다.

**세부 수용 조건** 1/1 통과

- `clause/ucie_971` · **pass** · A dead link is reported on both dies and stays reported; a reset brings it back without leftovers.

**다음 조치 · 담당 제안 UCIe 상태 제어** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-ucie-995

**[ucie/995](../../index.html#sdd/ucie/995) · Agree on the same streaming format**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-995](../trace/IP-ucie-995.md) → [V-ucie-995](../trace/V-ucie-995.md)

**Micro Architecture Planning** · [MA-LINK-STATE](../microarchitecture/MA-LINK-STATE.md#ip-ucie-995) (primary) · [MA-PROFILE](../microarchitecture/MA-PROFILE.md#ip-ucie-995) (shared)

**요구사항** 양단이 Streaming과 Format 6을 협상하고 필수 기능 없는 상대와는 LinkError로 종료해야 한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-STATE` UCIe 상태 제어 → `ucie/995`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. 각 링크의 협상·절전·재훈련·기동 실패를 독립적으로 처리한다.

**Concept to GDS · shared** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-PROFILE` HBF 링크 프로파일 → `ucie/995`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. 동기화·오류 메시지와 ID·USER 폭을 HBF 설정에 맞게 전달한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 4건

- implementation · [rtl/ucie/ucie_adapter_lsm.sv L252](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L252)
- implementation · [rtl/ucie/ucie_adapter_pkg.sv L178](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_pkg.sv#L178)
- implementation · [rtl/ucie/ucie_adapter_pkg.sv L182](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_pkg.sv#L182)
- evidence · [ontology/mapping/mapwork/ac/runs/format6.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/format6.json)
- evidence · [ontology/mapping/mapwork/ac/runs/func.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json)
- evidence · [ontology/mapping/mapwork/ac/runs/stream.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/stream.json)

**세부 수용 조건** 1/1 통과

- `clause/ucie_995` · **pass** · Each side advertises the streaming protocol with flit format 6; a partner without it ends in a link error.

**다음 조치 · 담당 제안 UCIe 상태 제어** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-ucie-999

**[ucie/999](../../index.html#sdd/ucie/999) · Keep a session intact during retraining**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-999](../trace/IP-ucie-999.md) → [V-ucie-999](../trace/V-ucie-999.md)

**Micro Architecture Planning** · [MA-LINK-STATE](../microarchitecture/MA-LINK-STATE.md#ip-ucie-999) (primary)

**요구사항** 전송 중 재훈련을 주입해 세션을 유지하고 수락한 모든 명령을 유실·중복 없이 완료한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-STATE` UCIe 상태 제어 → `ucie/999`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. 각 링크의 협상·절전·재훈련·기동 실패를 독립적으로 처리한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 3건

- implementation · [rtl/ucie/ucie_adapter_lsm.sv L283](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L283)
- implementation · [rtl/ucie/ucie_adapter_lsm.sv L289](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L289)
- evidence · [ontology/mapping/mapwork/ac/runs/func.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json)
- evidence · [ontology/mapping/mapwork/ac/runs/link.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json)

**세부 수용 조건** 1/1 통과

- `clause/ucie_999` · **pass** · A Retrain of the link costs time only: no command is lost, the session goes on.

**다음 조치 · 담당 제안 UCIe 상태 제어** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-ucie-999_2

**[ucie/999_2](../../index.html#sdd/ucie/999_2) · Replay damaged traffic in order**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-999_2](../trace/IP-ucie-999_2.md) → [V-ucie-999_2](../trace/V-ucie-999_2.md)

**Micro Architecture Planning** · [MA-LINK-DATA](../microarchitecture/MA-LINK-DATA.md#ip-ucie-999_2) (primary)

**요구사항** 손상·유실·중복 플릿, ACK 유실과 연속 오류를 주입한다. 정상 데이터가 순서대로 한 번씩 전달되어야 한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-DATA` UCIe 데이터 전송 → `ucie/999_2`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. CRC·재전송·흐름 제어를 적용해 요청과 응답의 짝을 보존한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 6건

- implementation · [rtl/ucie/ucie_adapter_rx.sv L182](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_rx.sv#L182)
- implementation · [rtl/ucie/ucie_adapter_tx.sv L121](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_tx.sv#L121)
- evidence · [ontology/mapping/mapwork/ac/runs/func.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json)
- evidence · [ontology/mapping/mapwork/ac/runs/link.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json)

**세부 수용 조건** 1/1 통과

- `clause/ucie_999_2` · **pass** · Data transfer is reliable: damaged, lost and doubled flits are repeated, everything arrives once and in order.

**다음 조치 · 담당 제안 UCIe 데이터 전송** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-ucie-999_3

**[ucie/999_3](../../index.html#sdd/ucie/999_3) · Enter or decline a low-power state safely**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-999_3](../trace/IP-ucie-999_3.md) → [V-ucie-999_3](../trace/V-ucie-999_3.md)

**Micro Architecture Planning** · [MA-LINK-STATE](../microarchitecture/MA-LINK-STATE.md#ip-ucie-999_3) (primary)

**요구사항** L1과 L2 각각에 대해 양단 진입·유휴·복귀 후 상태와 데이터가 보존돼야 한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-STATE` UCIe 상태 제어 → `ucie/999_3`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. 각 링크의 협상·절전·재훈련·기동 실패를 독립적으로 처리한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/ucie/ucie_adapter_lsm.sv L144](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L144)
- evidence · [ontology/mapping/mapwork/ac/runs/func.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json)

**세부 수용 조건** 0/1 통과

- `clause/ucie_999_3` · **gap** · The adapter manages the power states of the link (L1, L2).

**다음 조치 · 담당 제안 UCIe 상태 제어** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 저전력 상태 진입 대신 L1·L2 요청을 거절한다. 거절 시험 통과는 진입과 복귀를 보장하지 않는다.
