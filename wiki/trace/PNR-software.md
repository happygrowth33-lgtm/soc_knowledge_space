# Software integration

**Micro Architecture Planning** · [MA-COHERENCE · Read-after-write ordering](../microarchitecture/MA-COHERENCE.md) · [MA-CONFIG · Job table dispatch](../microarchitecture/MA-CONFIG.md) · [MA-EXPERT · Expert compute tile](../microarchitecture/MA-EXPERT.md) · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md) · [MA-HOST · Host work and maintenance](../microarchitecture/MA-HOST.md) · [MA-ISSUE · Tile issue schedule](../microarchitecture/MA-ISSUE.md) · [MA-PROPOSED-LIFE · NAND service life policy](../microarchitecture/MA-PROPOSED-LIFE.md) · [MA-PROPOSED-LINKFW · Link discovery and management](../microarchitecture/MA-PROPOSED-LINKFW.md) · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md) · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md)

`PNR-software` · [Guide](../guide.md) · [Design status](../../index.html)

Test the firmware and controller together on the target hardware.

This work needs its own review outside the block layout flow.

## 설계 기록 · software

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

## 별도 판정

펌웨어·제어 경로를 하드웨어와 함께 검증해야 한다.

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [npu/R3](IP-npu-R3.md) | 한 회로와 펌웨어로 여러 모델 실행 | partial | [blocked](V-npu-R3.md) |
| [npu/R14](IP-npu-R14.md) | 전문가 엔진의 제어 대기 방지 | full | [gap](V-npu-R14.md) |
| [npu/R16](IP-npu-R16.md) | 제어 CPU의 발행 시간과 점유율 | full | [gap](V-npu-R16.md) |
| [npu/R21](IP-npu-R21.md) | 백그라운드 플래시 관리 | full | [gap](V-npu-R21.md) |
| [npu/R22](IP-npu-R22.md) | 호스트 명령 크기와 로짓 보존 | partial | [gap](V-npu-R22.md) |
| [npu/R15](IP-npu-R15.md) | 어텐션 타일의 제어 대기 방지 | partial | [gap](V-npu-R15.md) |
| [npu/R19](IP-npu-R19.md) | 플래시 페이지 유실 기록과 스텝 재실행 | partial | [gap](V-npu-R19.md) |
| [npu/R23](IP-npu-R23.md) | 쓰기 완료 뒤 읽기와 반복 결정성 | partial | [gap](V-npu-R23.md) |

## 신규 조건 · not_applicable

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-ECC-04](IP-NAND-ECC-04.md) | 오류 경계와 FW 반환 | unassessed | [시험 예정](V-NAND-ECC-04.md) |
| [NAND-LIFE-04](IP-NAND-LIFE-04.md) | FW 기동과 유지보수 상태 | unassessed | [시험 예정](V-NAND-LIFE-04.md) |
| [UCIE-DISC](IP-UCIE-DISC.md) | Streaming 소프트웨어 발견 경로 | unassessed | [차단](V-UCIE-DISC.md) |
| [UCIE-CSR](IP-UCIE-CSR.md) | 링크 제어와 원인 캡처 | unassessed | [시험 예정](V-UCIE-CSR.md) |
| [UCIE-LOG](IP-UCIE-LOG.md) | 오류 분류·원인 보존과 IRQ | unassessed | [시험 예정](V-UCIE-LOG.md) |
| [UCIE-MGMT](IP-UCIE-MGMT.md) | 관리 프로토콜과 UDA 선택 | unassessed | [조건부](V-UCIE-MGMT.md) |
| [UCIE-ENUM](IP-UCIE-ENUM.md) | 선택 열거·인터럽트와 UEDT | unassessed | [조건부](V-UCIE-ENUM.md) |
