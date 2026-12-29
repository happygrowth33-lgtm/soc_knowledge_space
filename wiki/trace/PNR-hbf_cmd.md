# Flash command interface

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md) · [MA-CORE · NAND geometry adapter](../microarchitecture/MA-CORE.md) · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md) · [MA-PROPOSED-ONFI · NAND device bring-up](../microarchitecture/MA-PROPOSED-ONFI.md) · [MA-PROPOSED-PROFILE · Candidate NAND devices](../microarchitecture/MA-PROPOSED-PROFILE.md) · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md) · [MA-READ-SENSE · Sense and transfer overlap](../microarchitecture/MA-READ-SENSE.md) · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md) · [MA-TSV-DATA · Vertical data path](../microarchitecture/MA-TSV-DATA.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`PNR-hbf_cmd` · [Guide](../guide.md) · [Design status](../../index.html)

Issue commands to the flash dies.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/hbf_cmd)

## 설계 기록 · hbf_cmd

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

the only one that talks to the flash dies

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_cmd_asap7_900_cg | 15,546 |  | 1,826 / 1,188 | 0 routing violations |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/nand_cmd](IP-hbf-nand_cmd.md) | NAND 명령과 스케줄링 | full | [gap](V-hbf-nand_cmd.md) |
| [nand/N01](IP-nand-N01.md) | 두 코어 채널의 명령 분배 | full | [pass](V-nand-N01.md) |
| [nand/N02](IP-nand-N02.md) | 명령 정체 중 페이로드 유지 | full | [pass](V-nand-N02.md) |
| [nand/N03](IP-nand-N03.md) | 무정체 명령 발행 간격 | full | [pass](V-nand-N03.md) |
| [nand/N04](IP-nand-N04.md) | 쓰기·소거 기아 방지 | full | [pass](V-nand-N04.md) |
| [nand/N05](IP-nand-N05.md) | 플레인 busy 반영 공백 차단 | full | [pass](V-nand-N05.md) |
| [nand/N06](IP-nand-N06.md) | 센스 보고 역압과 중복 방지 | full | [pass](V-nand-N06.md) |
| [nand/N07](IP-nand-N07.md) | 부팅 엔진과 일반 경로 소유권 전환 | full | [pass](V-nand-N07.md) |
| [nand/N08](IP-nand-N08.md) | 코어 리셋 후 명령 진행 복구 | full | [pass](V-nand-N08.md) |
| [nand/N09](IP-nand-N09.md) | 무응답 플레인 격리와 복귀 | partial | [gap](V-nand-N09.md) |
| [tsv/T01](IP-tsv-T01.md) | 양방향 데이터와 비트 순서 | full | [pass](V-tsv-T01.md) |
| [tsv/T02](IP-tsv-T02.md) | 정체 중 명령 무손실 전달 | full | [pass](V-tsv-T02.md) |
| [tsv/T03](IP-tsv-T03.md) | 경로별 리셋과 플레인 상태 분리 | full | [pass](V-tsv-T03.md) |

## 신규 조건 · not_run

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-REF-05](IP-NAND-REF-05.md) | HBF 내부 코어 계약 | unassessed | [차단](V-NAND-REF-05.md) |
| [NAND-ONFI-04](IP-NAND-ONFI-04.md) | 타이밍·순서·장애 복구 | unassessed | [시험 예정](V-NAND-ONFI-04.md) |
| [NAND-BW-02](IP-NAND-BW-02.md) | 다중 플레인·LUN 중첩 | unassessed | [시험 예정](V-NAND-BW-02.md) |
