# Complete attention tile

**Micro Architecture Planning** · [MA-ATTN · Attention tile and KV buffering](../microarchitecture/MA-ATTN.md) · [MA-ISSUE · Tile issue schedule](../microarchitecture/MA-ISSUE.md) · [MA-STA · Clock and reset crossings](../microarchitecture/MA-STA.md)

`PNR-attn_tile` · [Guide](../guide.md) · [Design status](../../index.html)

Combine 128 FP8 rows and their supporting blocks.

Last ASAP7 stage · wires drawn · [Open block history](../../index.html#pnr/attn_tile)

## 설계 기록 · attn_tile

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

whole FP8 attention tile (128 rows), blocks as macros

**기록 단계 · wires drawn**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| attn_tile_asap7_1000_cg | 0 | 34 |  | both supplies in four pieces, joined only by the level above; timing not evaluated |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L114) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [npu/R5](IP-npu-R5.md) | 어텐션의 키·값·헤드·블록 형상 | partial | [gap](V-npu-R5.md) |
| [npu/R18](IP-npu-R18.md) | 합성 후 블록·컨트롤러 주파수 | partial | [gap](V-npu-R18.md) |
| [npu/R15](IP-npu-R15.md) | 어텐션 타일의 제어 대기 방지 | partial | [gap](V-npu-R15.md) |
