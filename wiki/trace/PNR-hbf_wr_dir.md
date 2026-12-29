# Write directory

**Micro Architecture Planning** · [MA-FAULT · Package fault containment](../microarchitecture/MA-FAULT.md) · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md) · [MA-READ-RETRY · Read retry and remap](../microarchitecture/MA-READ-RETRY.md) · [MA-WR-COLLECT · Write fragment collection](../microarchitecture/MA-WR-COLLECT.md)

`PNR-hbf_wr_dir` · [Guide](../guide.md) · [Design status](../../index.html)

Track pages waiting for the device to program them.

**Original review note** · The signal that confirms a mapping update has changed.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/hbf_wr_dir)

## 설계 기록 · hbf_wr_dir

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

pages that wait for their program

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_wr_dir_asap7_900_cg_hard_v4 | 41,558 |  | 1,261 / 841 | 0 routing violations |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L57) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 변경 영향 · 재검토

매핑 갱신의 완료 신호가 변경되었다.

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/write_sizes](IP-hbf-write_sizes.md) | 64 B 조각을 모아 4 KiB 쓰기 | partial | [gap](V-hbf-write_sizes.md) |
| [need/collect](IP-hbf-collect.md) | 쓰기 조각 수집과 시간 제한 | full | [pass](V-hbf-collect.md) |
| [need/pending](IP-hbf-pending.md) | 보류할 수 있는 쓰기 수 | full | [gap](V-hbf-pending.md) |
| [nand/N30](IP-nand-N30.md) | 매핑 변경 중 재시도 데이터 일관성 | partial | [blocked · 관찰](V-nand-N30.md) |

## 신규 조건 · not_run

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-ECC-03](IP-NAND-ECC-03.md) | 적응형 읽기와 매핑 세대 | unassessed | [차단](V-NAND-ECC-03.md) |
