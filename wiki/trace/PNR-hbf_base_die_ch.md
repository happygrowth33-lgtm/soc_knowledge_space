# Complete base die channel

**Micro Architecture Planning** · [MA-CHANNEL · Channel partitioning](../microarchitecture/MA-CHANNEL.md) · [MA-PROPOSED-SUPPLY · Array throughput sizing](../microarchitecture/MA-PROPOSED-SUPPLY.md) · [MA-WEIGHT · Expert weight delivery](../microarchitecture/MA-WEIGHT.md)

`PNR-hbf_base_die_ch` · [Guide](../guide.md) · [Design status](../../index.html)

Combine the physical blocks for one HBF channel.

**Original review note** · Repeat the integration test after changes to the read and write paths.

Last ASAP7 stage · clock tree · [Open block history](../../index.html#pnr/hbf_base_die_ch)

## 설계 기록 · hbf_base_die_ch

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

whole strip of one channel, blocks as macros (trial t5)

**기록 단계 · clock tree**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_base_die_ch_asap7_1000_STAGES0_t5 | 75,346 | 9 | ≈ 865 | set-up -137 ps in 6 paths; 8 of 4,577 output pins too slow with the wire of the neighbour |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L48) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 변경 영향 · 재검토

읽기·쓰기 하위 블록의 변경으로 통합 검증이 필요하다.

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
