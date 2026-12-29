# System integration

**Micro Architecture Planning** · [MA-BRIDGE · Compute die bridge](../microarchitecture/MA-BRIDGE.md) · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md) · [MA-COHERENCE · Read-after-write ordering](../microarchitecture/MA-COHERENCE.md) · [MA-DMA · Channel DMA recovery](../microarchitecture/MA-DMA.md) · [MA-EXPERT · Expert compute tile](../microarchitecture/MA-EXPERT.md) · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md) · [MA-HOST · Host work and maintenance](../microarchitecture/MA-HOST.md) · [MA-ID · Transaction identity](../microarchitecture/MA-ID.md) · [MA-ISSUE · Tile issue schedule](../microarchitecture/MA-ISSUE.md) · [MA-MEM · Memory mesh arbitration](../microarchitecture/MA-MEM.md) · [MA-PROPOSED-COMPLY · Link compliance plan](../microarchitecture/MA-PROPOSED-COMPLY.md) · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md) · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md) · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md) · [MA-STA · Clock and reset crossings](../microarchitecture/MA-STA.md) · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md) · [MA-WEIGHT · Expert weight delivery](../microarchitecture/MA-WEIGHT.md)

`PNR-system` · [Guide](../guide.md) · [Design status](../../index.html)

Test the complete path across the integrated design.

This work needs its own review outside the block layout flow.

## 설계 기록 · system

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

## 별도 판정

통합 설계와 전체 경로의 판정이 필요하다.

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/channels](IP-hbf-channels.md) | 독립 클록으로 동작하는 16개 채널 | full | [gap](V-hbf-channels.md) |
| [need/rate](IP-hbf-rate.md) | 스택당 3.072 TB/s 읽기 대역폭 | full | [gap](V-hbf-rate.md) |
| [nand/N42](IP-nand-N42.md) | 수명 종료와 호스트 경보 정책 | partial | [gap](V-nand-N42.md) |
| [npu/R1](IP-npu-R1.md) | 전문가 가중치 공급 대역폭 | full | [gap](V-npu-R1.md) |
| [npu/R4](IP-npu-R4.md) | 전문가 형상·선택 수·활성값 폭 | partial | [gap](V-npu-R4.md) |
| [npu/R2](IP-npu-R2.md) | HBM에 둔 가중치 링 | full | [gap](V-npu-R2.md) |
| [npu/R9](IP-npu-R9.md) | 메모리 평면의 동시 처리량 | full | [gap](V-npu-R9.md) |
| [npu/R10](IP-npu-R10.md) | 블록 반환 지연의 99백분위수 | full | [gap](V-npu-R10.md) |
| [npu/R11](IP-npu-R11.md) | 포트의 읽기·쓰기 동시 처리량 | full | [gap](V-npu-R11.md) |
| [npu/R12](IP-npu-R12.md) | 다이 간 양방향 브리지 | full | [gap](V-npu-R12.md) |
| [npu/R13](IP-npu-R13.md) | 두 번째 평면의 활성값과 합계 전송 | full | [gap](V-npu-R13.md) |
| [npu/R17](IP-npu-R17.md) | 타일 간 클록 위상 여유 | full | [gap](V-npu-R17.md) |
| [npu/R18](IP-npu-R18.md) | 합성 후 블록·컨트롤러 주파수 | partial | [gap](V-npu-R18.md) |
| [npu/R23](IP-npu-R23.md) | 쓰기 완료 뒤 읽기와 반복 결정성 | partial | [gap](V-npu-R23.md) |
| [sys/S31](IP-sys-S31.md) | 미완료 DMA와 링크 단절의 원자성 | partial | [gap](V-sys-S31.md) |
| [sys/S32](IP-sys-S32.md) | 늦은 응답과 재사용 ID 분리 | partial | [gap](V-sys-S32.md) |
| [sys/S33](IP-sys-S33.md) | 스텝 경계의 그룹 번호 재사용 | partial | [gap](V-sys-S33.md) |
| [sys/S34](IP-sys-S34.md) | 한 스택의 장애 격리와 부분 운전 | partial | [gap](V-sys-S34.md) |
| [sys/S35](IP-sys-S35.md) | 64개 채널 전체의 데이터 오류 전파 | partial | [gap](V-sys-S35.md) |
| [sys/S36](IP-sys-S36.md) | 혼합 부하 QoS와 장시간 진행 | partial | [gap](V-sys-S36.md) |
| [sys/S37](IP-sys-S37.md) | 클록·리셋 도메인 경계 전수 점검 | partial | [gap](V-sys-S37.md) |
| [sys/S38](IP-sys-S38.md) | 생산 리비전 혼합과 인터페이스 식별 | unknown | [gap](V-sys-S38.md) |

## 신규 조건 · external

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-BW-03](IP-NAND-BW-03.md) | 전 채널 SG3 유효 대역폭 | unassessed | [차단](V-NAND-BW-03.md) |
| [UCIE-TOP](IP-UCIE-TOP.md) | 단일 모듈과 채널 독립성 | unassessed | [시험 예정](V-UCIE-TOP.md) |
| [UCIE-GOLD](IP-UCIE-GOLD.md) | 독립 상대와 어댑터 준수 시험 | unassessed | [차단](V-UCIE-GOLD.md) |
