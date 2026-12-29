# AXI read port

**Micro Architecture Planning** · [MA-ID · Transaction identity](../microarchitecture/MA-ID.md) · [MA-LOG · Channel event capture](../microarchitecture/MA-LOG.md) · [MA-PROPOSED-MARGIN · NAND correction margin](../microarchitecture/MA-PROPOSED-MARGIN.md) · [MA-READ-AXI · AXI read ingress](../microarchitecture/MA-READ-AXI.md) · [MA-READ-ECC · Tagged ECC pipeline](../microarchitecture/MA-READ-ECC.md)

`PNR-hbf_rd_port` · [Guide](../guide.md) · [Design status](../../index.html)

Handle requests and responses on one of four read ports.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/hbf_rd_port)

## 설계 기록 · hbf_rd_port

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

one of four AXI read ports

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_rd_port_asap7_900_PL_LG7XD3_cg_hard_p3 | 42,707 |  | 1,103 / 734 | 0 routing violations |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L54) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/read_sizes](IP-hbf-read_sizes.md) | 64 B 단위의 페이지 내 읽기 | full | [pass](V-hbf-read_sizes.md) |
| [need/read_order](IP-hbf-read_order.md) | 동일 ID의 읽기 응답 순서 | partial | [gap](V-hbf-read_order.md) |
| [need/read_status](IP-hbf-read_status.md) | 읽기 상태 코드와 오류 보고 | full | [blocked](V-hbf-read_status.md) |

## 신규 조건 · not_run

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-ECC-04](IP-NAND-ECC-04.md) | 오류 경계와 FW 반환 | unassessed | [시험 예정](V-NAND-ECC-04.md) |
