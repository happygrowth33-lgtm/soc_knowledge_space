# Read path

**Micro Architecture Planning** · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md) · [MA-READ-AXI · AXI read ingress](../microarchitecture/MA-READ-AXI.md) · [MA-READ-RETRY · Read retry and remap](../microarchitecture/MA-READ-RETRY.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`PNR-hbf_rd_core` · [Guide](../guide.md) · [Design status](../../index.html)

Connect the read ports, page directories, decoders and 44 page memories.

**Original review note** · Check timing again for the read directory.

Last ASAP7 stage · clock tree · [Open block history](../../index.html#pnr/hbf_rd_core)

## 설계 기록 · hbf_rd_core

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

read path: ports, directories, decoders and 44 memories for the pages

**기록 단계 · clock tree**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_rd_core_asap7_1000_cg_c3 | 157,703 | 56 | ≈ 1,017 | 7 slow edges |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L40) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 변경 영향 · 재검토

하위 hbf_rd_dir의 타이밍을 다시 확인해야 한다.

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/batch](IP-hbf-batch.md) | 같은 페이지의 읽기 묶음 | partial | [gap](V-hbf-batch.md) |
| [nand/N26](IP-nand-N26.md) | NAND 데이터 스크램블 순서 | partial | [gap](V-nand-N26.md) |
| [need/retry](IP-hbf-retry.md) | 읽기 전압을 바꿔 재시도 | partial | [gap](V-hbf-retry.md) |
| [nand/N29](IP-nand-N29.md) | 호스트·자동 판독 재시도 | full | [pass](V-nand-N29.md) |

## 신규 조건 · not_run

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-BW-01](IP-NAND-BW-01.md) | 플레인 공급량 하한 | unassessed | [시험 예정](V-NAND-BW-01.md) |
