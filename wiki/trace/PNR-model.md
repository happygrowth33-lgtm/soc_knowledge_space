# Model evaluation

**Micro Architecture Planning** · [MA-CONFIG · Job table dispatch](../microarchitecture/MA-CONFIG.md) · [MA-MODEL-PERF · Whole-step performance model](../microarchitecture/MA-MODEL-PERF.md) · [MA-PROPOSED-ONFI · NAND device bring-up](../microarchitecture/MA-PROPOSED-ONFI.md) · [MA-PROPOSED-PROFILE · Candidate NAND devices](../microarchitecture/MA-PROPOSED-PROFILE.md) · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md)

`PNR-model` · [Guide](../guide.md) · [Design status](../../index.html)

This result covers a model. It has no individual block layout.

This work needs its own review outside the block layout flow.

## 설계 기록 · model

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

## 별도 판정

모델 평가다. 개별 게이트 배치와 연결하지 않는다.

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [npu/R7](IP-npu-R7.md) | 길이가 다른 요청의 동시 실행 | partial | [gap](V-npu-R7.md) |
| [npu/R8](IP-npu-R8.md) | 모델과 문맥 길이별 플래시 활용률 | model | [pass (모델)](V-npu-R8.md) |

## 신규 조건 · not_applicable

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-REF-01](IP-NAND-REF-01.md) | 4 Gb SLC 기능 기준 | unassessed | [시험 예정](V-NAND-REF-01.md) |
| [NAND-REF-04](IP-NAND-REF-04.md) | XL-FLASH Gen3 저지연 비교 | unassessed | [시험 예정](V-NAND-REF-04.md) |
| [NAND-ONFI-03](IP-NAND-ONFI-03.md) | 경로와 처리량 단위 분리 | unassessed | [시험 예정](V-NAND-ONFI-03.md) |
| [NAND-BW-01](IP-NAND-BW-01.md) | 플레인 공급량 하한 | unassessed | [시험 예정](V-NAND-BW-01.md) |
