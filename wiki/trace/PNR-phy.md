# Physical link

**Micro Architecture Planning** · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md) · [MA-PROPOSED-COMPLY · Link compliance plan](../microarchitecture/MA-PROPOSED-COMPLY.md) · [MA-PROPOSED-IFACE · UCIe boundary handshakes](../microarchitecture/MA-PROPOSED-IFACE.md) · [MA-PROPOSED-ONFI · NAND device bring-up](../microarchitecture/MA-PROPOSED-ONFI.md) · [MA-PROPOSED-REPLAY · Flit replay design review](../microarchitecture/MA-PROPOSED-REPLAY.md) · [MA-PROPOSED-SI · Physical lane margins](../microarchitecture/MA-PROPOSED-SI.md) · [MA-PROPOSED-TRAIN · Lane training and repair](../microarchitecture/MA-PROPOSED-TRAIN.md)

`PNR-phy` · [Guide](../guide.md) · [Design status](../../index.html)

Measure the electrical behavior of the PHY and link on hardware.

This work needs its own review outside the block layout flow.

## 설계 기록 · phy

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

## 별도 판정

실물 PHY와 링크의 전기 측정이 필요하다.

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/phy](IP-hbf-phy.md) | 64레인 UCIe PHY | deferred | [deferred](V-hbf-phy.md) |

## 신규 조건 · external

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-ONFI-02](IP-NAND-ONFI-02.md) | ONFI 6.0 고속 모드 | unassessed | [조건부](V-NAND-ONFI-02.md) |
| [UCIE-LOSS](IP-UCIE-LOSS.md) | 무표시 유실·중복의 처리 계약 | unassessed | [차단](V-UCIE-LOSS.md) |
| [UCIE-RDI](IP-UCIE-RDI.md) | RDI 리셋·클록·데이터 전송 | unassessed | [시험 예정](V-UCIE-RDI.md) |
| [UCIE-LANE](IP-UCIE-LANE.md) | 바이트·레인·Valid 정렬 | unassessed | [시험 예정](V-UCIE-LANE.md) |
| [UCIE-SBINIT](IP-UCIE-SBINIT.md) | 측대역 초기화와 기동 실패 | unassessed | [시험 예정](V-UCIE-SBINIT.md) |
| [UCIE-REPAIR](IP-UCIE-REPAIR.md) | 메인밴드 초기화와 레인 수리 | unassessed | [시험 예정](V-UCIE-REPAIR.md) |
| [UCIE-TRAIN](IP-UCIE-TRAIN.md) | 훈련 시퀀스와 속도 확정 | unassessed | [시험 예정](V-UCIE-TRAIN.md) |
| [UCIE-RECAL](IP-UCIE-RECAL.md) | 운영 중 재보정과 오류 경로 | unassessed | [조건부](V-UCIE-RECAL.md) |
| [UCIE-BUMP](IP-UCIE-BUMP.md) | UCIe-A x64 패키지 연결 | unassessed | [차단](V-UCIE-BUMP.md) |
| [UCIE-TXRX](IP-UCIE-TXRX.md) | 전기 송수신과 등화 | unassessed | [차단](V-UCIE-TXRX.md) |
| [UCIE-CLOCK](IP-UCIE-CLOCK.md) | 클록·전원·유휴 상태 | unassessed | [차단](V-UCIE-CLOCK.md) |
| [UCIE-SBPHY](IP-UCIE-SBPHY.md) | 사이드밴드 전기 경계 | unassessed | [차단](V-UCIE-SBPHY.md) |
| [UCIE-BER](IP-UCIE-BER.md) | BER 경계와 재전송 능력 | unassessed | [차단](V-UCIE-BER.md) |
| [UCIE-PHYTEST](IP-UCIE-PHYTEST.md) | 독립 PHY 적합성 시험 | unassessed | [차단](V-UCIE-PHYTEST.md) |
