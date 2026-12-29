# Write control

**Micro Architecture Planning** · [MA-ADMIN · Management register file](../microarchitecture/MA-ADMIN.md) · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md) · [MA-COHERENCE · Read-after-write ordering](../microarchitecture/MA-COHERENCE.md) · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md) · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md) · [MA-PROPOSED-LIFE · NAND service life policy](../microarchitecture/MA-PROPOSED-LIFE.md) · [MA-PROPOSED-ONFI · NAND device bring-up](../microarchitecture/MA-PROPOSED-ONFI.md) · [MA-READ-AXI · AXI read ingress](../microarchitecture/MA-READ-AXI.md) · [MA-READ-RETRY · Read retry and remap](../microarchitecture/MA-READ-RETRY.md) · [MA-WR-COLLECT · Write fragment collection](../microarchitecture/MA-WR-COLLECT.md) · [MA-WR-RESP · Write completion and recovery](../microarchitecture/MA-WR-RESP.md)

`PNR-hbf_wr_ctl` · [Guide](../guide.md) · [Design status](../../index.html)

Track host commands, pending pages and write responses.

**Original review note** · Check the write directory connections and timing.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/hbf_wr_ctl)

## 설계 기록 · hbf_wr_ctl

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

write path, the host's half: commands, waiting pages, answers

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_wr_ctl_asap7_1000_cg_v2_e1 | 22,927 | 13 | 1,164 / 793 | 0 routing violations; 1 slow edge |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L41) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 변경 영향 · 재검토

hbf_wr_dir 매크로와의 접속 및 타이밍을 다시 확인해야 한다.

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/raw](IP-hbf-raw.md) | 쓰기 후 읽기의 일관성 | partial | [gap](V-hbf-raw.md) |
| [need/write_sizes](IP-hbf-write_sizes.md) | 64 B 조각을 모아 4 KiB 쓰기 | partial | [gap](V-hbf-write_sizes.md) |
| [need/collect](IP-hbf-collect.md) | 쓰기 조각 수집과 시간 제한 | full | [pass](V-hbf-collect.md) |
| [need/pending](IP-hbf-pending.md) | 보류할 수 있는 쓰기 수 | full | [gap](V-hbf-pending.md) |
| [need/write_answer](IP-hbf-write_answer.md) | 플래시 저장 후 쓰기 응답 | full | [gap](V-hbf-write_answer.md) |
| [need/types](IP-hbf-types.md) | AxUSER의 명령 종류 구분 | full | [gap](V-hbf-types.md) |
| [nand/N30](IP-nand-N30.md) | 매핑 변경 중 재시도 데이터 일관성 | partial | [blocked · 관찰](V-nand-N30.md) |

## 신규 조건 · not_run

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-ONFI-04](IP-NAND-ONFI-04.md) | 타이밍·순서·장애 복구 | unassessed | [시험 예정](V-NAND-ONFI-04.md) |
| [NAND-LIFE-02](IP-NAND-LIFE-02.md) | FTL 원자성·퇴역·예비 소진 | unassessed | [시험 예정](V-NAND-LIFE-02.md) |
