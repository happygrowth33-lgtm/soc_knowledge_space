# Support the required expert shapes

**Micro Architecture Planning** · [MA-EXPERT · Expert compute tile](../microarchitecture/MA-EXPERT.md)

`IP-npu-R4` · [Guide](../guide.md) · [Design status](../../index.html)

Sweep expert count, activation width and token count. Reject a configuration that exceeds the 75.5 Mbit budget.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R4)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → IP-npu-R4 → [V-npu-R4](V-npu-R4.md)

Physical design · [npu_disp](PNR-npu_disp.md) · [pe_group_fp4](PNR-pe_group_fp4.md) · [system](PNR-system.md)

## Source and acceptance

[soc.md L24](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L24)

Review the [subsystem test](SS-EXEC.md) and [Needs evidence](V-npu-R4.md) for this requirement.

## 설계 기록 · 전문가 형상·선택 수·활성값 폭

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → `npu/R4` → [검증 gap](V-npu-R4.md)

## 판정할 조건

입력 8192에서 4비트 2048토큰·8비트 1024토큰, 선택 32, 전문가 2048 및 2종 형상을 시험한다. 75.5 Mbit 초과는 거부한다.

## 출처

docs/design/soc.md:24

## 구현 기준선

`partial` · 활성값 저장소와 선택 경로가 있다. 8비트 최대 형상 및 복수 전문가 형식의 전체 범위는 미확인이다.

- [rtl/engine/expert_engine.sv L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/engine/expert_engine.sv#L129)
- [rtl/soc/eng_adapter.sv L126](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter.sv#L126)
- [tools/soc/check_table.py L116](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tools/soc/check_table.py#L116)

## 추적

[시험·증거·보류 사유](V-npu-R4.md) → [npu_disp · accepted](PNR-npu_disp.md) / [pe_group_fp4 · accepted](PNR-pe_group_fp4.md) / [system · 별도 판정](PNR-system.md)
