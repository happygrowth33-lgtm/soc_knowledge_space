# Die and package

**Micro Architecture Planning** · [MA-AREA · Floorplan envelopes](../microarchitecture/MA-AREA.md) · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md) · [MA-CLK · Reference and identity capture](../microarchitecture/MA-CLK.md) · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md) · [MA-CORE · NAND geometry adapter](../microarchitecture/MA-CORE.md) · [MA-PROPOSED-COMPLY · Link compliance plan](../microarchitecture/MA-PROPOSED-COMPLY.md) · [MA-PROPOSED-LIFE · NAND service life policy](../microarchitecture/MA-PROPOSED-LIFE.md) · [MA-PROPOSED-PROFILE · Candidate NAND devices](../microarchitecture/MA-PROPOSED-PROFILE.md) · [MA-PROPOSED-SI · Physical lane margins](../microarchitecture/MA-PROPOSED-SI.md) · [MA-PROPOSED-TRAIN · Lane training and repair](../microarchitecture/MA-PROPOSED-TRAIN.md) · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md) · [MA-RAILS · Power sequencing](../microarchitecture/MA-RAILS.md) · [MA-READ-SENSE · Sense and transfer overlap](../microarchitecture/MA-READ-SENSE.md) · [MA-STA · Clock and reset crossings](../microarchitecture/MA-STA.md) · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md) · [MA-THERM · Thermal rate control](../microarchitecture/MA-THERM.md) · [MA-TRIP · Emergency power shutdown](../microarchitecture/MA-TRIP.md) · [MA-TSV-DATA · Vertical data path](../microarchitecture/MA-TSV-DATA.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`PNR-package` · [Guide](../guide.md) · [Design status](../../index.html)

Verify the assembled die, package or board.

This work needs its own review outside the block layout flow.

## 설계 기록 · package

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

## 별도 판정

다이·패키지 또는 보드 수준의 물리 검증이 필요하다.

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [npu/R20](IP-npu-R20.md) | 다이 면적과 배선 사용률 | partial | [gap](V-npu-R20.md) |
| [tsv/T01](IP-tsv-T01.md) | 양방향 데이터와 비트 순서 | full | [pass](V-tsv-T01.md) |
| [tsv/T02](IP-tsv-T02.md) | 정체 중 명령 무손실 전달 | full | [pass](V-tsv-T02.md) |
| [tsv/T03](IP-tsv-T03.md) | 경로별 리셋과 플레인 상태 분리 | full | [pass](V-tsv-T03.md) |
| [need/outline](IP-hbf-outline.md) | 베이스 다이 크기와 모듈 배치 | partial | [gap](V-hbf-outline.md) |
| [tsv/T23](IP-tsv-T23.md) | 적층 순서와 미러링 연결성 | unknown | [gap](V-tsv-T23.md) |
| [tsv/T24](IP-tsv-T24.md) | TSV 지연·누화·스큐 예산 | unknown | [gap](V-tsv-T24.md) |
| [tsv/T25](IP-tsv-T25.md) | 전원 TSV 전류와 접지 귀환 | unknown | [gap](V-tsv-T25.md) |
| [tsv/T26](IP-tsv-T26.md) | 응력 금지영역과 본딩 정렬 | unknown | [gap](V-tsv-T26.md) |
| [tsv/T27](IP-tsv-T27.md) | 열 사이클 후 접속 신뢰성 | unknown | [gap](V-tsv-T27.md) |
| [tsv/T28](IP-tsv-T28.md) | 적층 수율과 예비선 정책 | unknown | [gap](V-tsv-T28.md) |
| [sys/S25](IP-sys-S25.md) | 외부·다이 간 범프 ESD 등급 구분 | unknown | [gap](V-sys-S25.md) |
| [sys/S26](IP-sys-S26.md) | 전원 범프의 외부 보호 | unknown | [gap](V-sys-S26.md) |
| [sys/S27](IP-sys-S27.md) | MTBF와 연간 고장률 근거 | unknown | [gap](V-sys-S27.md) |
| [sys/S28](IP-sys-S28.md) | 다이별 선별과 적층 단계별 추적 | unknown | [gap](V-sys-S28.md) |
| [sys/S29](IP-sys-S29.md) | 전원·열·타이밍 동시 최악 조건 | unknown | [gap](V-sys-S29.md) |
| [sys/S30](IP-sys-S30.md) | 조립·보드 연결 최종 일치 | unknown | [gap](V-sys-S30.md) |
| [sys/S01](IP-sys-S01.md) | 전원 인가 순서와 램프 시작 | partial | [gap](V-sys-S01.md) |
| [sys/S02](IP-sys-S02.md) | 전원 상승·하강 기울기 | unknown | [gap](V-sys-S02.md) |
| [sys/S03](IP-sys-S03.md) | 전원 레일 관계와 종료 순서 | unknown | [gap](V-sys-S03.md) |
| [sys/S04](IP-sys-S04.md) | 고전압 감시 핀과 절연 | unknown | [gap](V-sys-S04.md) |
| [sys/S05](IP-sys-S05.md) | 외부 기준 클록과 내부 변환 | partial | [gap](V-sys-S05.md) |
| [sys/S06](IP-sys-S06.md) | 순간 저전압과 역급전 차단 | partial | [gap](V-sys-S06.md) |
| [sys/S07](IP-sys-S07.md) | 기동 스트랩과 장치 식별 | partial | [gap](V-sys-S07.md) |
| [sys/S13](IP-sys-S13.md) | 냉각 상실 시 패키지 안전 종료 | partial | [gap](V-sys-S13.md) |
| [sys/S14](IP-sys-S14.md) | 센서 고장과 갱신 지연 대응 | partial | [gap](V-sys-S14.md) |

## 신규 조건 · external

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-REF-03](IP-NAND-REF-03.md) | V10 375단 전력 효율 비교 | unassessed | [차단](V-NAND-REF-03.md) |
| [NAND-LIFE-03](IP-NAND-LIFE-03.md) | 열 평형과 지속 대역폭 | unassessed | [차단](V-NAND-LIFE-03.md) |
| [UCIE-LANE](IP-UCIE-LANE.md) | 바이트·레인·Valid 정렬 | unassessed | [시험 예정](V-UCIE-LANE.md) |
| [UCIE-REPAIR](IP-UCIE-REPAIR.md) | 메인밴드 초기화와 레인 수리 | unassessed | [시험 예정](V-UCIE-REPAIR.md) |
| [UCIE-BUMP](IP-UCIE-BUMP.md) | UCIe-A x64 패키지 연결 | unassessed | [차단](V-UCIE-BUMP.md) |
| [UCIE-TXRX](IP-UCIE-TXRX.md) | 전기 송수신과 등화 | unassessed | [차단](V-UCIE-TXRX.md) |
| [UCIE-CLOCK](IP-UCIE-CLOCK.md) | 클록·전원·유휴 상태 | unassessed | [차단](V-UCIE-CLOCK.md) |
| [UCIE-SBPHY](IP-UCIE-SBPHY.md) | 사이드밴드 전기 경계 | unassessed | [차단](V-UCIE-SBPHY.md) |
| [UCIE-PHYTEST](IP-UCIE-PHYTEST.md) | 독립 PHY 적합성 시험 | unassessed | [차단](V-UCIE-PHYTEST.md) |
