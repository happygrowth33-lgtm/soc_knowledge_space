# Block management

**Micro Architecture Planning** · [MA-BLOCK · Bad-block retirement](../microarchitecture/MA-BLOCK.md) · [MA-ER-AUTO · Automatic erase scheduling](../microarchitecture/MA-ER-AUTO.md) · [MA-LOG · Channel event capture](../microarchitecture/MA-LOG.md) · [MA-PROPOSED-LIFE · NAND service life policy](../microarchitecture/MA-PROPOSED-LIFE.md) · [MA-READ-ECC · Tagged ECC pipeline](../microarchitecture/MA-READ-ECC.md) · [MA-READ-RETRY · Read retry and remap](../microarchitecture/MA-READ-RETRY.md) · [MA-WEAR · Wear and refresh policy](../microarchitecture/MA-WEAR.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md) · [MA-WR-RESP · Write completion and recovery](../microarchitecture/MA-WR-RESP.md)

`PNR-hbf_blk` · [Guide](../guide.md) · [Design status](../../index.html)

Track spare blocks, wear and read counts.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/hbf_blk)

## 설계 기록 · hbf_blk

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

tables of blocks: spares, wear, counters

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_blk_asap7_1000_cg_v3 | 30,293 | 15 | 1,094 / 738 | 0 routing violations |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/read_status](IP-hbf-read_status.md) | 읽기 상태 코드와 오류 보고 | full | [blocked](V-hbf-read_status.md) |
| [need/write_order](IP-hbf-write_order.md) | 블록 내 페이지 쓰기 순서 | partial | [gap](V-hbf-write_order.md) |
| [need/program_fail](IP-hbf-program_fail.md) | 프로그램 실패 후 복구 | full | [pass](V-hbf-program_fail.md) |
| [need/read_count](IP-hbf-read_count.md) | 블록별 읽기 횟수와 경고 | full | [pass](V-hbf-read_count.md) |
| [need/bad_blocks](IP-hbf-bad_blocks.md) | 불량 블록 교체와 퇴역 | full | [gap](V-hbf-bad_blocks.md) |
| [need/reduced](IP-hbf-reduced.md) | 퇴역 블록 지도 유지 | full | [gap](V-hbf-reduced.md) |
| [need/wear](IP-hbf-wear.md) | 마모 평준화 | full | [gap](V-hbf-wear.md) |
| [need/zones](IP-hbf-zones.md) | 영역 교환과 소거 횟수 | full | [pass](V-hbf-zones.md) |
| [nand/N35](IP-nand-N35.md) | 불량 블록 교체와 예비 소진 | full | [pass](V-nand-N35.md) |
| [nand/N36](IP-nand-N36.md) | 마지막 예비 블록 경보 | partial | [gap](V-nand-N36.md) |
| [nand/N37](IP-nand-N37.md) | 마모 분산 모드 전환 | full | [pass](V-nand-N37.md) |
| [nand/N38](IP-nand-N38.md) | 한계 및 평균 P/E 횟수 조회 | full | [pass](V-nand-N38.md) |
| [nand/N39](IP-nand-N39.md) | 리프레시용 물리 블록 읽기 횟수 | full | [pass](V-nand-N39.md) |
| [need/refresh](IP-hbf-refresh.md) | 보존을 위한 데이터 재기록 | full | [gap](V-hbf-refresh.md) |
| [nand/N34](IP-nand-N34.md) | 프로그램 실패의 오류 범위 | full | [pass](V-nand-N34.md) |

## 신규 조건 · not_run

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-LIFE-01](IP-NAND-LIFE-01.md) | 수명과 교란에 따른 판독 한계 | unassessed | [차단](V-NAND-LIFE-01.md) |
| [NAND-LIFE-02](IP-NAND-LIFE-02.md) | FTL 원자성·퇴역·예비 소진 | unassessed | [시험 예정](V-NAND-LIFE-02.md) |
