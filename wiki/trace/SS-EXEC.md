# Expert and attention engines

`SS-EXEC` · [Guide](../guide.md) · [Design status](../../index.html)

Check model dimensions and deliver the right weights, activations, keys and values to each engine.

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → SS-EXEC · [Open this subsystem](../../index.html#arch/SS-EXEC)

## Sources and test procedure

[soc.md L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L21) · [soc.md L24](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L24)

**Test setup** · Run the four-channel, 32-row expert bench for both target models with the network enabled. Match each output to its reference and measure useful bytes.

**Pass criterion** · Each channel reaches at least 191.5 GB/s for M4 and 191.3 GB/s for V4.1-Flash in this bench. Every checked output matches the reference.

**Save for review** · Model and engine parameters, before and after traffic counts, output comparison and run duration

Example · [npu/R1](IP-npu-R1.md) → [Needs evidence](V-npu-R1.md) → [npu_disp](PNR-npu_disp.md) · Block accepted / [pe_group_fp4](PNR-pe_group_fp4.md) · Block accepted / [system](PNR-system.md) · Separate scope

## Baseline review · 6 requirements

1 model only · 5 need evidence

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [npu/R1](IP-npu-R1.md) | [soc.md L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L21) | With four channels and 32 rows, compare bandwidth before and after the mesh. Each channel should reach 191.5 GB/s for M4 and 191.3 GB/s for V4.1-Flash. | [Needs evidence](V-npu-R1.md) | [npu_disp](PNR-npu_disp.md) · Block accepted<br>[pe_group_fp4](PNR-pe_group_fp4.md) · Block accepted<br>[system](PNR-system.md) · Separate scope |
| [npu/R4](IP-npu-R4.md) | [soc.md L24](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L24) | Sweep expert count, activation width and token count. Reject a configuration that exceeds the 75.5 Mbit budget. | [Needs evidence](V-npu-R4.md) | [npu_disp](PNR-npu_disp.md) · Block accepted<br>[pe_group_fp4](PNR-pe_group_fp4.md) · Block accepted<br>[system](PNR-system.md) · Separate scope |
| [npu/R5](IP-npu-R5.md) | [soc.md L25](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L25) | Compare keys, values, head counts and block sizes at their limits against the reference attention calculation. | [Needs evidence](V-npu-R5.md) | [attn_tile](PNR-attn_tile.md) · Wires drawn<br>[attn_head](PNR-attn_head.md) · Block accepted |
| [npu/R6](IP-npu-R6.md) | [soc.md L26](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L26) | Sweep the key spacing, dimensions, heads and selection count. Compare each ranked list with the reference. | [Needs evidence](V-npu-R6.md) | [block_topk](PNR-block_topk.md) · Block accepted |
| [npu/R7](IP-npu-R7.md) | [soc.md L27](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L27) | Mix 8K and 114K contexts in the same scheduling table and measure the cost of alignment and scheduling. | [Needs evidence](V-npu-R7.md) | [model](PNR-model.md) · Separate scope |
| [npu/R8](IP-npu-R8.md) | [soc.md L28](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L28) | For M4, check at least 92% utilization at 8K, 32K and 114K and 89% at 294K. For V4.1-Flash, check 73% at 8K and 69% at 114K. | [Model only](V-npu-R8.md) | [model](PNR-model.md) · Separate scope |

## 설계 기록 · 전문가·어텐션 실행

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → SS-EXEC

모델별 형상과 선택 수를 검사하고 가중치·활성값·키와 값을 연산기에 공급한다.

6건 · gap 5 · pass (모델) 1

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [npu/R1](IP-npu-R1.md) | 전문가 가중치 공급 대역폭 | full | [gap](V-npu-R1.md) | [npu_disp · accepted](PNR-npu_disp.md) / [pe_group_fp4 · accepted](PNR-pe_group_fp4.md) / [system · 별도 판정](PNR-system.md) |
| [npu/R4](IP-npu-R4.md) | 전문가 형상·선택 수·활성값 폭 | partial | [gap](V-npu-R4.md) | [npu_disp · accepted](PNR-npu_disp.md) / [pe_group_fp4 · accepted](PNR-pe_group_fp4.md) / [system · 별도 판정](PNR-system.md) |
| [npu/R5](IP-npu-R5.md) | 어텐션의 키·값·헤드·블록 형상 | partial | [gap](V-npu-R5.md) | [attn_tile · wires drawn](PNR-attn_tile.md) / [attn_head · accepted](PNR-attn_head.md) |
| [npu/R6](IP-npu-R6.md) | 인덱스 검색과 상위 블록 선택 | partial | [gap](V-npu-R6.md) | [block_topk · accepted](PNR-block_topk.md) |
| [npu/R7](IP-npu-R7.md) | 길이가 다른 요청의 동시 실행 | partial | [gap](V-npu-R7.md) | [model · 별도 판정](PNR-model.md) |
| [npu/R8](IP-npu-R8.md) | 모델과 문맥 길이별 플래시 활용률 | model | [pass (모델)](V-npu-R8.md) | [model · 별도 판정](PNR-model.md) |
