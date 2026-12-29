# Physical flash devices

**Micro Architecture Planning** · [MA-BLOCK · Bad-block retirement](../microarchitecture/MA-BLOCK.md) · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md) · [MA-CORE · NAND geometry adapter](../microarchitecture/MA-CORE.md) · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md) · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md) · [MA-PROPOSED-LIFE · NAND service life policy](../microarchitecture/MA-PROPOSED-LIFE.md) · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md) · [MA-PROPOSED-ONFI · NAND device bring-up](../microarchitecture/MA-PROPOSED-ONFI.md) · [MA-PROPOSED-PROFILE · Candidate NAND devices](../microarchitecture/MA-PROPOSED-PROFILE.md) · [MA-READ-ECC · Tagged ECC pipeline](../microarchitecture/MA-READ-ECC.md) · [MA-READ-SENSE · Sense and transfer overlap](../microarchitecture/MA-READ-SENSE.md) · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`PNR-media` · [Guide](../guide.md) · [Design status](../../index.html)

Compare the flash model with supplier data and physical samples.

This work needs its own review outside the block layout flow.

## 설계 기록 · media

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

## 별도 판정

코어 NAND 실물과 모델의 경계. 공급사·공정 증거가 필요하다.

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [nand/N08](IP-nand-N08.md) | 코어 리셋 후 명령 진행 복구 | full | [pass](V-nand-N08.md) |
| [nand/N09](IP-nand-N09.md) | 무응답 플레인 격리와 복귀 | partial | [gap](V-nand-N09.md) |
| [nand/N19](IP-nand-N19.md) | 페이지·블록·플레인 형상 일치 | partial | [gap](V-nand-N19.md) |
| [nand/N20](IP-nand-N20.md) | 센스 지연과 이중 래치 | unknown | [gap](V-nand-N20.md) |
| [nand/N21](IP-nand-N21.md) | 프로그램·소거 타이밍과 상태 | unknown | [gap](V-nand-N21.md) |
| [nand/N22](IP-nand-N22.md) | 미소거·역순·불완전 페이지 기록 금지 | partial | [gap](V-nand-N22.md) |
| [nand/N23](IP-nand-N23.md) | 공장 불량 블록 접근 차단 | full | [pass](V-nand-N23.md) |
| [nand/N24](IP-nand-N24.md) | 프로그램·소거 도중의 전원 차단 내성 | partial | [gap](V-nand-N24.md) |
| [nand/N25](IP-nand-N25.md) | 존재하지 않는 물리 블록 주소 | partial | [gap](V-nand-N25.md) |
| [nand/N27](IP-nand-N27.md) | 레거시·전체 코어 모델 핀 호환 | unknown | [gap](V-nand-N27.md) |
| [nand/N32](IP-nand-N32.md) | 수명·온도별 원시 셀 오류 분포 | unknown | [gap](V-nand-N32.md) |
| [nand/N33](IP-nand-N33.md) | 정정 후 비트 오류율 한계 | unknown | [gap](V-nand-N33.md) |
| [nand/N40](IP-nand-N40.md) | 고온 대기 중 데이터 보존 | unknown | [gap](V-nand-N40.md) |
| [nand/N41](IP-nand-N41.md) | 전원 차단 후 보존 한계 고지 | partial | [gap](V-nand-N41.md) |
| [nand/N43](IP-nand-N43.md) | 읽기 교란 한계와 리프레시 여유 | partial | [gap](V-nand-N43.md) |
| [nand/N44](IP-nand-N44.md) | 인접 셀 프로그램 교란과 부분 손상 | unknown | [gap](V-nand-N44.md) |

## 신규 조건 · external

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-REF-01](IP-NAND-REF-01.md) | 4 Gb SLC 기능 기준 | unassessed | [시험 예정](V-NAND-REF-01.md) |
| [NAND-REF-02](IP-NAND-REF-02.md) | SK hynix 321단 1 Tb TLC | unassessed | [차단](V-NAND-REF-02.md) |
| [NAND-REF-03](IP-NAND-REF-03.md) | V10 375단 전력 효율 비교 | unassessed | [차단](V-NAND-REF-03.md) |
| [NAND-REF-04](IP-NAND-REF-04.md) | XL-FLASH Gen3 저지연 비교 | unassessed | [시험 예정](V-NAND-REF-04.md) |
| [NAND-REF-05](IP-NAND-REF-05.md) | HBF 내부 코어 계약 | unassessed | [차단](V-NAND-REF-05.md) |
| [NAND-ONFI-04](IP-NAND-ONFI-04.md) | 타이밍·순서·장애 복구 | unassessed | [시험 예정](V-NAND-ONFI-04.md) |
| [NAND-ECC-01](IP-NAND-ECC-01.md) | BCH 저장 공간 경계 | unassessed | [시험 예정](V-NAND-ECC-01.md) |
| [NAND-LIFE-01](IP-NAND-LIFE-01.md) | 수명과 교란에 따른 판독 한계 | unassessed | [차단](V-NAND-LIFE-01.md) |
