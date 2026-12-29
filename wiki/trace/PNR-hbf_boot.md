# Startup and shutdown

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md) · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md) · [MA-PROPOSED-LIFE · NAND service life policy](../microarchitecture/MA-PROPOSED-LIFE.md) · [MA-PROPOSED-ONFI · NAND device bring-up](../microarchitecture/MA-PROPOSED-ONFI.md) · [MA-RAILS · Power sequencing](../microarchitecture/MA-RAILS.md) · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md) · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md)

`PNR-hbf_boot` · [Guide](../guide.md) · [Design status](../../index.html)

Restore saved tables at startup and save them during shutdown.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/hbf_boot)

## 설계 기록 · hbf_boot

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

start-up, saved tables, orderly stop

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_boot_asap7_900_cg_hard | 40,715 |  | 1,014 / 669 | 0 routing violations |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [nand/N07](IP-nand-N07.md) | 부팅 엔진과 일반 경로 소유권 전환 | full | [pass](V-nand-N07.md) |
| [need/nand_init](IP-hbf-nand_init.md) | 전원 인가 후 NAND 초기화 | partial | [gap](V-hbf-nand_init.md) |
| [need/stop](IP-hbf-stop.md) | 정상 종료와 테이블 보존 | full | [gap](V-hbf-stop.md) |
| [nand/N10](IP-nand-N10.md) | NAND 전원 인가 초기화 | full | [pass](V-nand-N10.md) |
| [nand/N11](IP-nand-N11.md) | 공장 불량 마크에서 초기 매핑 생성 | full | [pass](V-nand-N11.md) |
| [nand/N12](IP-nand-N12.md) | 정상 종료와 서비스 중 전원 상실 구분 | full | [pass](V-nand-N12.md) |
| [nand/N13](IP-nand-N13.md) | 웜 리셋의 유효 RAM 표 유지 | full | [pass](V-nand-N13.md) |
| [nand/N14](IP-nand-N14.md) | 다른 형상의 저장 표 거부 | full | [pass](V-nand-N14.md) |
| [nand/N15](IP-nand-N15.md) | 불완전한 안전 종료 사본 배제 | full | [pass](V-nand-N15.md) |
| [nand/N16](IP-nand-N16.md) | 부팅 표 기록 실패 블록 격리 | full | [pass](V-nand-N16.md) |
| [nand/N17](IP-nand-N17.md) | 저장 표 읽기 레벨 재시도 | full | [pass](V-nand-N17.md) |
| [nand/N18](IP-nand-N18.md) | 사본 일련번호 순환과 세대 충돌 | partial | [gap](V-nand-N18.md) |
| [need/power_up](IP-hbf-power_up.md) | 전원 인가와 READY 진입 | full | [blocked](V-hbf-power_up.md) |

## 신규 조건 · not_run

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-ONFI-01](IP-NAND-ONFI-01.md) | 부팅 시 장치 식별 | unassessed | [시험 예정](V-NAND-ONFI-01.md) |
| [NAND-LIFE-02](IP-NAND-LIFE-02.md) | FTL 원자성·퇴역·예비 소진 | unassessed | [시험 예정](V-NAND-LIFE-02.md) |
