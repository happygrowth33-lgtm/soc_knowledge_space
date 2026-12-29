# 신규 설계 요구사항

[홈](../../README.md) · [ARD](../ARD.md) · [추적표](index.md) · [신규 조건](proposals.md)

이 표의 상태는 신규 조건에 대한 검증 계획이다. 시험 예정은 아직 판정하지 않았고, 차단은 결함 또는 선행 자료 부족, 조건부는 기능 채택 때 시험이 필요하다는 뜻이다. 기존 P&R 기록은 변경 영향 검토에만 사용한다.

[NAND 후보](profiles.md) · [UCIe 절별 검토](UCIe.md)

## NAND · 21건

시험 예정 12 · 차단 7 · 조건부 2

| 하위 계통 | IP 조건 | 검증 계획 | 판정 근거와 선행 조건 |
| --- | --- | --- | --- |
| [SS-PROFILE](SS-PROFILE.md) | [NAND-REF-01](IP-NAND-REF-01.md) 4 Gb SLC 기능 기준 | [시험 예정](V-NAND-REF-01.md) | 기하 구조 검증용이며 실장 증거는 없다. |
| [SS-PROFILE](SS-PROFILE.md) | [NAND-REF-02](IP-NAND-REF-02.md) SK hynix 321단 1 Tb TLC | [차단](V-NAND-REF-02.md) | 부품 번호, 코어 데이터시트와 실제 셀 분포가 필요하다. |
| [SS-PROFILE](SS-PROFILE.md) | [NAND-REF-03](IP-NAND-REF-03.md) V10 375단 전력 효율 비교 | [차단](V-NAND-REF-03.md) | 비교 표본과 측정 조건이 미공개다. |
| [SS-PROFILE](SS-PROFILE.md) | [NAND-REF-04](IP-NAND-REF-04.md) XL-FLASH Gen3 저지연 비교 | [시험 예정](V-NAND-REF-04.md) | 제품군과 프로토타입의 측정 조건이 다르다. |
| [SS-PROFILE](SS-PROFILE.md) | [NAND-REF-05](IP-NAND-REF-05.md) HBF 내부 코어 계약 | [차단](V-NAND-REF-05.md) | 내부 코어는 프로젝트 모델이다. 공급사 계약과 실물이 필요하다. |
| [SS-ONFI](SS-ONFI.md) | [NAND-ONFI-01](IP-NAND-ONFI-01.md) 부팅 시 장치 식별 | [시험 예정](V-NAND-ONFI-01.md) | ONFI용 탐색기는 별도 설계 대상이다. |
| [SS-ONFI](SS-ONFI.md) | [NAND-ONFI-02](IP-NAND-ONFI-02.md) ONFI 6.0 고속 모드 | [조건부](V-NAND-ONFI-02.md) | ONFI 6.0 PHY와 해당 부품을 채택할 때 적용한다. |
| [SS-ONFI](SS-ONFI.md) | [NAND-ONFI-03](IP-NAND-ONFI-03.md) 경로와 처리량 단위 분리 | [시험 예정](V-NAND-ONFI-03.md) | 선택한 매체의 명시적 어댑터 계약이 필요하다. |
| [SS-ONFI](SS-ONFI.md) | [NAND-ONFI-04](IP-NAND-ONFI-04.md) 타이밍·순서·장애 복구 | [시험 예정](V-NAND-ONFI-04.md) | 축소 시간 모델과 실물 타이밍 표를 각각 판정한다. |
| [SS-SUPPLY](SS-SUPPLY.md) | [NAND-BW-01](IP-NAND-BW-01.md) 플레인 공급량 하한 | [시험 예정](V-NAND-BW-01.md) | 산술 회귀와 실제 병렬성 입증을 분리한다. |
| [SS-SUPPLY](SS-SUPPLY.md) | [NAND-BW-02](IP-NAND-BW-02.md) 다중 플레인·LUN 중첩 | [시험 예정](V-NAND-BW-02.md) | 플레인 수만으로 독립 동작을 가정할 수 없다. |
| [SS-SUPPLY](SS-SUPPLY.md) | [NAND-BW-03](IP-NAND-BW-03.md) 전 채널 SG3 유효 대역폭 | [차단](V-NAND-BW-03.md) | 실물 다중 채널, 수율·열 조건과 PHY 증거가 없다. |
| [SS-SUPPLY](SS-SUPPLY.md) | [NAND-BW-04](IP-NAND-BW-04.md) 속도 등급과 스택 구성 | [시험 예정](V-NAND-BW-04.md) | 최대치와 장치별 지원 광고를 구분한다. |
| [SS-MARGIN](SS-MARGIN.md) | [NAND-ECC-01](IP-NAND-ECC-01.md) BCH 저장 공간 경계 | [시험 예정](V-NAND-ECC-01.md) | SLC 기준 부품은 현 형식의 직접 저장에 부족하다. |
| [SS-MARGIN](SS-MARGIN.md) | [NAND-ECC-02](IP-NAND-ECC-02.md) BCH와 LDPC 선택 평가 | [조건부](V-NAND-ECC-02.md) | LDPC는 선택 후보이며 구현 근거가 없다. |
| [SS-MARGIN](SS-MARGIN.md) | [NAND-ECC-03](IP-NAND-ECC-03.md) 적응형 읽기와 매핑 세대 | [차단](V-NAND-ECC-03.md) | host_repeats에서 별도 명령 사이 재기록 시 1/64개 전송 단위가 0x4였다. 세대 처리 계약이 필요하다. |
| [SS-MARGIN](SS-MARGIN.md) | [NAND-ECC-04](IP-NAND-ECC-04.md) 오류 경계와 FW 반환 | [시험 예정](V-NAND-ECC-04.md) | 호스트와 장치 재시도 모드를 따로 시험한다. |
| [SS-LIFE](SS-LIFE.md) | [NAND-LIFE-01](IP-NAND-LIFE-01.md) 수명과 교란에 따른 판독 한계 | [차단](V-NAND-LIFE-01.md) | 매체별 분포, 표본 수와 허용 한계가 미확정이다. |
| [SS-LIFE](SS-LIFE.md) | [NAND-LIFE-02](IP-NAND-LIFE-02.md) FTL 원자성·퇴역·예비 소진 | [시험 예정](V-NAND-LIFE-02.md) | 시뮬레이션과 실물 전원 차단을 구분한다. |
| [SS-LIFE](SS-LIFE.md) | [NAND-LIFE-03](IP-NAND-LIFE-03.md) 열 평형과 지속 대역폭 | [차단](V-NAND-LIFE-03.md) | 패키지 열저항·냉각 조건과 지속 성능 합격선이 필요하다. |
| [SS-LIFE](SS-LIFE.md) | [NAND-LIFE-04](IP-NAND-LIFE-04.md) FW 기동과 유지보수 상태 | [시험 예정](V-NAND-LIFE-04.md) | 프로파일 ID는 관리 메타데이터이며 새 MMIO 주소가 아니다. |

## UCIE · 41건

시험 예정 21 · 차단 13 · 조건부 7

| 하위 계통 | IP 조건 | 검증 계획 | 판정 근거와 선행 조건 |
| --- | --- | --- | --- |
| [SS-STREAM](SS-STREAM.md) | [UCIE-TOP](IP-UCIE-TOP.md) 단일 모듈과 채널 독립성 | [시험 예정](V-UCIE-TOP.md) | 단일 모듈은 HBF 선택이다. 멀티모듈과 리타이머는 별도 범위다. |
| [SS-STREAM](SS-STREAM.md) | [UCIE-NEG](IP-UCIE-NEG.md) Streaming과 Format 6의 양단 협상 | [시험 예정](V-UCIE-NEG.md) | 기존 내부 협상 시험을 외부 상대에 확대한다. |
| [SS-STREAM](SS-STREAM.md) | [UCIE-GATE](IP-UCIE-GATE.md) 링크 기동과 첫 거래 경계 | [차단](V-UCIE-GATE.md) | 기준선의 조기 요청 차단 항목이 남았다. 후속 기동 시험만으로 해제하지 않는다. |
| [SS-STREAM](SS-STREAM.md) | [UCIE-FORMAT](IP-UCIE-FORMAT.md) Format 6 바이트 소유권 | [시험 예정](V-UCIE-FORMAT.md) | 250 B에는 프로토콜 정보도 들어 있다. |
| [SS-STREAM](SS-STREAM.md) | [UCIE-AOU](IP-UCIE-AOU.md) AoU HBF Profile 선택과 Sync | [차단](V-UCIE-AOU.md) | 현재 hbf_link_cfg는 Basic Profile을 선택한다. AoU 부록 D는 개발 중이다. |
| [SS-STREAM](SS-STREAM.md) | [UCIE-AXI](IP-UCIE-AXI.md) 다중 포트 AXI 식별과 크레딧 | [차단](V-UCIE-AXI.md) | HBF 프로파일 인코더·디코더와 독립 상대 검증이 필요하다. |
| [SS-STREAM](SS-STREAM.md) | [UCIE-AOUERR](IP-UCIE-AOUERR.md) AoU 오류 메시지 책임 | [차단](V-UCIE-AOUERR.md) | AoU 0.8 부록 D에서 독립 Error 인코딩을 확인하지 못했다. |
| [SS-REPLAY](SS-REPLAY.md) | [UCIE-HDR](IP-UCIE-HDR.md) 재시도 헤더와 NOP | [시험 예정](V-UCIE-HDR.md) | 보드의 765조합 대조는 제한된 헤더 시험이다. |
| [SS-REPLAY](SS-REPLAY.md) | [UCIE-CRC](IP-UCIE-CRC.md) 두 구간 CRC와 비트 순서 | [시험 예정](V-UCIE-CRC.md) | KV260의 기본 CRC 대조와 양단 오류 전파를 나눠 검증한다. |
| [SS-REPLAY](SS-REPLAY.md) | [UCIE-REPLAY](IP-UCIE-REPLAY.md) ACK·NAK와 순번 순환 | [시험 예정](V-UCIE-REPLAY.md) | 구현의 버퍼 한도를 규격 전체의 고정 깊이로 해석하지 않는다. |
| [SS-REPLAY](SS-REPLAY.md) | [UCIE-LOSS](IP-UCIE-LOSS.md) 무표시 유실·중복의 처리 계약 | [차단](V-UCIE-LOSS.md) | 일반 모드 무표시 결함 진단에서 유실과 중복 각각 20/20 오인도가 관찰됐다. 프로젝트의 추가 무결성 목표다. |
| [SS-REPLAY](SS-REPLAY.md) | [UCIE-VENDOR](IP-UCIE-VENDOR.md) 전용 순번 확장의 격리 | [조건부](V-UCIE-VENDOR.md) | 전용 기능이며 상대 구분과 버전 교환을 검토해야 한다. |
| [SS-REPLAY](SS-REPLAY.md) | [UCIE-STATE](IP-UCIE-STATE.md) 재훈련과 세션 보존 | [시험 예정](V-UCIE-STATE.md) | 재훈련과 새 세션을 구분한다. |
| [SS-REPLAY](SS-REPLAY.md) | [UCIE-PM](IP-UCIE-PM.md) L1·L2 진입과 거절 | [조건부](V-UCIE-PM.md) | 현재 어댑터는 L1·L2를 거절한다. 채택 범위 확인이 필요하다. |
| [SS-REPLAY](SS-REPLAY.md) | [UCIE-PARITY](IP-UCIE-PARITY.md) 실시간 패리티 시험 | [조건부](V-UCIE-PARITY.md) | 현재 내부 어댑터의 미지원 기능이다. |
| [SS-IFACE](SS-IFACE.md) | [UCIE-RDI](IP-UCIE-RDI.md) RDI 리셋·클록·데이터 전송 | [시험 예정](V-UCIE-RDI.md) | PHY 모델과 실물 테스트의 타이밍 범위를 분리한다. |
| [SS-IFACE](SS-IFACE.md) | [UCIE-FDI](IP-UCIE-FDI.md) FDI 기동과 수신 활성화 | [시험 예정](V-UCIE-FDI.md) | FDI 준비 상태와 링크 기동 상태를 독립 관찰한다. |
| [SS-IFACE](SS-IFACE.md) | [UCIE-CANCEL](IP-UCIE-CANCEL.md) 저지연 플릿의 수신 취소 | [시험 예정](V-UCIE-CANCEL.md) | FDI 취소 시점과 상위 계층 확정 시점을 함께 기록한다. |
| [SS-IFACE](SS-IFACE.md) | [UCIE-STALL](IP-UCIE-STALL.md) Stall 요청·승인과 경계 | [시험 예정](V-UCIE-STALL.md) | FDI와 RDI의 사용 조건을 별도로 작성한다. |
| [SS-SB](SS-SB.md) | [UCIE-SBREG](IP-UCIE-SBREG.md) 사이드밴드 레지스터 요청 | [시험 예정](V-UCIE-SBREG.md) | 주소는 프로젝트 채널 기준 상대값이다. FW flash_reg는 32비트 경로다. |
| [SS-SB](SS-SB.md) | [UCIE-SBMSG](IP-UCIE-SBMSG.md) 데이터 유무별 사이드밴드 메시지 | [시험 예정](V-UCIE-SBMSG.md) | HBF p.27의 교차 참조와 UCIe 3.0 실제 장 번호를 구분한다. |
| [SS-SB](SS-SB.md) | [UCIE-SBCREDIT](IP-UCIE-SBCREDIT.md) 사이드밴드 진행·무결성 | [시험 예정](V-UCIE-SBCREDIT.md) | 타임아웃과 재전송 뒤 부수 효과를 추적한다. |
| [SS-TRAIN](SS-TRAIN.md) | [UCIE-LANE](IP-UCIE-LANE.md) 바이트·레인·Valid 정렬 | [시험 예정](V-UCIE-LANE.md) | 출력 패드와 수신 FIFO를 별도 관측한다. |
| [SS-TRAIN](SS-TRAIN.md) | [UCIE-SBINIT](IP-UCIE-SBINIT.md) 측대역 초기화와 기동 실패 | [시험 예정](V-UCIE-SBINIT.md) | 디지털 상태기와 아날로그 훈련 응답 모델을 구분한다. |
| [SS-TRAIN](SS-TRAIN.md) | [UCIE-REPAIR](IP-UCIE-REPAIR.md) 메인밴드 초기화와 레인 수리 | [시험 예정](V-UCIE-REPAIR.md) | UCIe 레인과 NAND TSV 수리는 독립 시험이다. |
| [SS-TRAIN](SS-TRAIN.md) | [UCIE-TRAIN](IP-UCIE-TRAIN.md) 훈련 시퀀스와 속도 확정 | [시험 예정](V-UCIE-TRAIN.md) | RTL의 AFE 응답은 전기적 여유의 증거가 아니다. |
| [SS-TRAIN](SS-TRAIN.md) | [UCIE-RECAL](IP-UCIE-RECAL.md) 운영 중 재보정과 오류 경로 | [조건부](V-UCIE-RECAL.md) | 상대와 PHY의 재보정 채택 범위를 확인한다. |
| [SS-SI](SS-SI.md) | [UCIE-BUMP](IP-UCIE-BUMP.md) UCIe-A x64 패키지 연결 | [차단](V-UCIE-BUMP.md) | 패키지 기판 배선과 추출 모델이 필요하다. |
| [SS-SI](SS-SI.md) | [UCIE-TXRX](IP-UCIE-TXRX.md) 전기 송수신과 등화 | [차단](V-UCIE-TXRX.md) | 아날로그 PHY 모델과 실물 측정이 필요하다. |
| [SS-SI](SS-SI.md) | [UCIE-CLOCK](IP-UCIE-CLOCK.md) 클록·전원·유휴 상태 | [차단](V-UCIE-CLOCK.md) | 전원망·클록 모델과 해당 패키지의 계측값이 없다. |
| [SS-SI](SS-SI.md) | [UCIE-SBPHY](IP-UCIE-SBPHY.md) 사이드밴드 전기 경계 | [차단](V-UCIE-SBPHY.md) | 패키지 부하·I/O 셀 사양이 필요하다. |
| [SS-SI](SS-SI.md) | [UCIE-BER](IP-UCIE-BER.md) BER 경계와 재전송 능력 | [차단](V-UCIE-BER.md) | 주입 시험이 통과해도 원시 BER의 통계 근거가 필요하다. |
| [SS-LINKFW](SS-LINKFW.md) | [UCIE-DISC](IP-UCIE-DISC.md) Streaming 소프트웨어 발견 경로 | [차단](V-UCIE-DISC.md) | 프로젝트 전용 CSR과 표준 Link Capability의 대응표가 필요하다. |
| [SS-LINKFW](SS-LINKFW.md) | [UCIE-CSR](IP-UCIE-CSR.md) 링크 제어와 원인 캡처 | [시험 예정](V-UCIE-CSR.md) | 이 주소는 내부 제어기 정의다. UCIe DVSEC 오프셋을 직접 쓰지 않는다. |
| [SS-LINKFW](SS-LINKFW.md) | [UCIE-LOG](IP-UCIE-LOG.md) 오류 분류·원인 보존과 IRQ | [시험 예정](V-UCIE-LOG.md) | 표준 상태와 HBF 로그의 대응 범위는 별도 검토한다. |
| [SS-LINKFW](SS-LINKFW.md) | [UCIE-MGMT](IP-UCIE-MGMT.md) 관리 프로토콜과 UDA 선택 | [조건부](V-UCIE-MGMT.md) | HBF Streaming 구현과 관리 기능의 범위가 다르다. |
| [SS-LINKFW](SS-LINKFW.md) | [UCIE-POWER](IP-UCIE-POWER.md) 고속 제한과 비상 종료 선택 | [조건부](V-UCIE-POWER.md) | UCIe 관리 능력 지원 선언과 제품 열 정책이 필요하다. |
| [SS-LINKFW](SS-LINKFW.md) | [UCIE-ENUM](IP-UCIE-ENUM.md) 선택 열거·인터럽트와 UEDT | [조건부](V-UCIE-ENUM.md) | Streaming 전용 FW 경로는 PCIe 계층 열거를 가정하지 않는다. |
| [SS-COMPLY](SS-COMPLY.md) | [UCIE-GOLD](IP-UCIE-GOLD.md) 독립 상대와 어댑터 준수 시험 | [차단](V-UCIE-GOLD.md) | 동일 RTL 루프백과 KV260 진단만으로 Golden Die 적합성을 입증할 수 없다. |
| [SS-COMPLY](SS-COMPLY.md) | [UCIE-PHYTEST](IP-UCIE-PHYTEST.md) 독립 PHY 적합성 시험 | [차단](V-UCIE-PHYTEST.md) | 실제 PHY와 Golden Die, 교정된 계측 환경이 필요하다. |
| [SS-COMPLY](SS-COMPLY.md) | [UCIE-SCOPE](IP-UCIE-SCOPE.md) 비채택 구성의 광고 차단 | [시험 예정](V-UCIE-SCOPE.md) | 기능 제외는 이번 설계 제안이며 규격의 일괄 면제 선언이 아니다. |
