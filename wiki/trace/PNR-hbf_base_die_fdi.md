# Link continuity

**Micro Architecture Planning** · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md) · [MA-PROPOSED-IFACE · UCIe boundary handshakes](../microarchitecture/MA-PROPOSED-IFACE.md) · [MA-PROPOSED-STREAM · HBF stream startup](../microarchitecture/MA-PROPOSED-STREAM.md) · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md) · [MA-WEIGHT · Expert weight delivery](../microarchitecture/MA-WEIGHT.md)

`PNR-hbf_base_die_fdi` · [Guide](../guide.md) · [Design status](../../index.html)

Keep the link alive while the adapter resets.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/hbf_base_die_fdi)

## 설계 기록 · hbf_base_die_fdi

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

keeps the link alive while the adapter is reset

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_base_die_fdi_asap7_900_cg | 170 |  | 4,123 / 2,713 | 0 routing violations |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L68) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/channels](IP-hbf-channels.md) | 독립 클록으로 동작하는 16개 채널 | full | [gap](V-hbf-channels.md) |
| [need/rate](IP-hbf-rate.md) | 스택당 3.072 TB/s 읽기 대역폭 | full | [gap](V-hbf-rate.md) |

## 신규 조건 · not_run

과거 블록 결과를 새 조건의 판정으로 사용하지 않는다.

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [NAND-BW-03](IP-NAND-BW-03.md) | 전 채널 SG3 유효 대역폭 | unassessed | [차단](V-NAND-BW-03.md) |
| [UCIE-TOP](IP-UCIE-TOP.md) | 단일 모듈과 채널 독립성 | unassessed | [시험 예정](V-UCIE-TOP.md) |
| [UCIE-FDI](IP-UCIE-FDI.md) | FDI 기동과 수신 활성화 | unassessed | [시험 예정](V-UCIE-FDI.md) |
| [UCIE-STALL](IP-UCIE-STALL.md) | Stall 요청·승인과 경계 | unassessed | [시험 예정](V-UCIE-STALL.md) |
