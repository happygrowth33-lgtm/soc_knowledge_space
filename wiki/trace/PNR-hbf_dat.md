# Write data path

**Micro Architecture Planning** · [MA-COHERENCE · Read-after-write ordering](../microarchitecture/MA-COHERENCE.md) · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md) · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md) · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md) · [MA-MEDIA · Media reliability envelope](../microarchitecture/MA-MEDIA.md) · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md) · [MA-PROPOSED-PROFILE · Candidate NAND devices](../microarchitecture/MA-PROPOSED-PROFILE.md) · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md) · [MA-READ-ECC · Tagged ECC pipeline](../microarchitecture/MA-READ-ECC.md) · [MA-READ-RETRY · Read retry and remap](../microarchitecture/MA-READ-RETRY.md) · [MA-READ-SENSE · Sense and transfer overlap](../microarchitecture/MA-READ-SENSE.md) · [MA-TSV-DATA · Vertical data path](../microarchitecture/MA-TSV-DATA.md) · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md) · [MA-WR-RESP · Write completion and recovery](../microarchitecture/MA-WR-RESP.md)

`PNR-hbf_dat` · [Guide](../guide.md) · [Design status](../../index.html)

Encode write data and decide which request reaches the flash dies next.

**Original review note** · The write plane now handles ownership and preemption differently.

Last ASAP7 stage · clock tree · [Open block history](../../index.html#pnr/hbf_dat)

## 설계 기록 · hbf_dat

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

write data, encoders and the arbiter at the flash dies

**기록 단계 · clock tree**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_dat_asap7_1000_cg_v4 | 98,004 | 11 | ≈ 1,082 | global routing: 398 places without room for all wires; 415 slow edges; 2 loads too large |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 변경 영향 · 재검토

하위 hbf_wr_pln의 소유권 유지와 선점 한도가 변경되었다.

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/raw](IP-hbf-raw.md) | 쓰기 후 읽기의 일관성 | partial | [gap](V-hbf-raw.md) |
| [need/write_order](IP-hbf-write_order.md) | 블록 내 페이지 쓰기 순서 | partial | [gap](V-hbf-write_order.md) |
| [need/program_fail](IP-hbf-program_fail.md) | 프로그램 실패 후 복구 | full | [pass](V-hbf-program_fail.md) |
| [need/write_answer](IP-hbf-write_answer.md) | 플래시 저장 후 쓰기 응답 | full | [gap](V-hbf-write_answer.md) |
| [need/nand_cmd](IP-hbf-nand_cmd.md) | NAND 명령과 스케줄링 | full | [gap](V-hbf-nand_cmd.md) |
| [nand/N01](IP-nand-N01.md) | 두 코어 채널의 명령 분배 | full | [pass](V-nand-N01.md) |
| [nand/N02](IP-nand-N02.md) | 명령 정체 중 페이로드 유지 | full | [pass](V-nand-N02.md) |
| [nand/N03](IP-nand-N03.md) | 무정체 명령 발행 간격 | full | [pass](V-nand-N03.md) |
| [nand/N04](IP-nand-N04.md) | 쓰기·소거 기아 방지 | full | [pass](V-nand-N04.md) |
| [nand/N05](IP-nand-N05.md) | 플레인 busy 반영 공백 차단 | full | [pass](V-nand-N05.md) |
| [nand/N06](IP-nand-N06.md) | 센스 보고 역압과 중복 방지 | full | [pass](V-nand-N06.md) |
| [nand/N26](IP-nand-N26.md) | NAND 데이터 스크램블 순서 | partial | [gap](V-nand-N26.md) |
| [need/ecc](IP-hbf-ecc.md) | 오류 정정과 비트 손실률 | full | [blocked](V-hbf-ecc.md) |
| [nand/N28](IP-nand-N28.md) | 코드워드의 오류 정정 경계 | full | [pass](V-nand-N28.md) |
| [nand/N31](IP-nand-N31.md) | 고정정 워드 경고와 데이터 유효성 | full | [pass](V-nand-N31.md) |
| [nand/N30](IP-nand-N30.md) | 매핑 변경 중 재시도 데이터 일관성 | partial | [blocked · 관찰](V-nand-N30.md) |
| [need/refresh](IP-hbf-refresh.md) | 보존을 위한 데이터 재기록 | full | [gap](V-hbf-refresh.md) |
| [nand/N34](IP-nand-N34.md) | 프로그램 실패의 오류 범위 | full | [pass](V-nand-N34.md) |

## 신규 조건 · not_run

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-REF-05](IP-NAND-REF-05.md) | HBF 내부 코어 계약 | unassessed | [차단](V-NAND-REF-05.md) |
| [NAND-BW-02](IP-NAND-BW-02.md) | 다중 플레인·LUN 중첩 | unassessed | [시험 예정](V-NAND-BW-02.md) |
| [NAND-ECC-01](IP-NAND-ECC-01.md) | BCH 저장 공간 경계 | unassessed | [시험 예정](V-NAND-ECC-01.md) |
| [NAND-ECC-03](IP-NAND-ECC-03.md) | 적응형 읽기와 매핑 세대 | unassessed | [차단](V-NAND-ECC-03.md) |
