# Expert and attention engines

`SS-EXEC` · [Guide](../guide.md) · [Design status](../../index.html)

Check model dimensions and deliver the right weights, activations, keys and values to each engine.

SoC requirement · [SOC-04](SOC-04.md)

| Requirement | Review |
| --- | --- |
| [Feed the expert engines at full speed](IP-npu-R1.md) | [Needs evidence](V-npu-R1.md) |
| [Support the required expert shapes](IP-npu-R4.md) | [Needs evidence](V-npu-R4.md) |
| [Handle different attention shapes](IP-npu-R5.md) | [Needs evidence](V-npu-R5.md) |
| [Select the right blocks in a single scan](IP-npu-R6.md) | [Needs evidence](V-npu-R6.md) |
| [Run short and long requests together](IP-npu-R7.md) | [Needs evidence](V-npu-R7.md) |
| [Keep the flash busy across context lengths](IP-npu-R8.md) | [Model only](V-npu-R8.md) |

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
