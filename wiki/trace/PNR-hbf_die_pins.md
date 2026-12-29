# Vertical interface registers

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md) · [MA-CORE · NAND geometry adapter](../microarchitecture/MA-CORE.md) · [MA-READ-SENSE · Sense and transfer overlap](../microarchitecture/MA-READ-SENSE.md) · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md) · [MA-TSV-DATA · Vertical data path](../microarchitecture/MA-TSV-DATA.md) · [MA-WR-PROG · Page program ordering](../microarchitecture/MA-WR-PROG.md)

`PNR-hbf_die_pins` · [Guide](../guide.md) · [Design status](../../index.html)

Register signals on the path to the vertical connections.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/hbf_die_pins)

## 설계 기록 · hbf_die_pins

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

one step of the registers on the way to the vertical connections

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_die_pins_asap7_1000_cg_hard_e1 | 43,000 |  | 1,003 / 869 | 0 routing violations |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L66) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [tsv/T01](IP-tsv-T01.md) | 양방향 데이터와 비트 순서 | full | [pass](V-tsv-T01.md) |
| [tsv/T02](IP-tsv-T02.md) | 정체 중 명령 무손실 전달 | full | [pass](V-tsv-T02.md) |
| [tsv/T03](IP-tsv-T03.md) | 경로별 리셋과 플레인 상태 분리 | full | [pass](V-tsv-T03.md) |
