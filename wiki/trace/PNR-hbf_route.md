# Request routing

**Micro Architecture Planning** · [MA-ADMIN · Management register file](../microarchitecture/MA-ADMIN.md) · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md) · [MA-COHERENCE · Read-after-write ordering](../microarchitecture/MA-COHERENCE.md) · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md) · [MA-READ-AXI · AXI read ingress](../microarchitecture/MA-READ-AXI.md) · [MA-WR-COLLECT · Write fragment collection](../microarchitecture/MA-WR-COLLECT.md)

`PNR-hbf_route` · [Guide](../guide.md) · [Design status](../../index.html)

Send incoming requests to the read path, write path or register bank.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/hbf_route)

## 설계 기록 · hbf_route

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

sends what arrives to the read path, the write path or the registers

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_route_asap7_900_cg_hard | 75,395 |  | 1,027 / 709 | 0 routing violations; 7 slow edges |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L39) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/raw](IP-hbf-raw.md) | 쓰기 후 읽기의 일관성 | partial | [gap](V-hbf-raw.md) |
| [need/types](IP-hbf-types.md) | AxUSER의 명령 종류 구분 | full | [gap](V-hbf-types.md) |
