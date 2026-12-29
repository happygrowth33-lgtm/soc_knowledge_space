# Whole-step performance model

[All plans](index.md) · [MA-MODEL-PERF in the dashboard](../../index.html#ma/MA-MODEL-PERF) · Draft · Revision `2e215fb7157c`

## Micro Architecture Planning

**Interface** · Model schedule and resource timings

Compose movement, compute and synchronization intervals for one step. Record hardware assumptions per run.

**Control, limits and open checks** · Compare configurations with the same input and concurrency. Keep modeled throughput separate from silicon timing.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/step_model.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-npu-R8

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-EXEC](../trace/SS-EXEC.md) → [IP-npu-R8](../trace/IP-npu-R8.md) → **MA-MODEL-PERF** · primary · SS-MODEL-PERF

[npu/R8 · Keep the flash busy across context lengths](../sdd/NPU.md#ip-npu-r8)

For M4, check at least 92% utilization at 8K, 32K and 114K and 89% at 294K. For V4.1-Flash, check 73% at 8K and 69% at 114K.

**RTL Implementation** · model · No reviewed RTL location

**Verification** · [V-npu-R8](../trace/V-npu-R8.md) · pass · 4/4 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R8)

- SOC.L28 · [minimax-m4 · 114400](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/chain.json) · pass · evaluated under npu/R8
- SOC.L28 · [minimax-m4 · 32000](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/chain.json) · pass · evaluated under npu/R8
- SOC.L28 · [minimax-m4 · 8000](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/chain.json) · pass · evaluated under npu/R8
- SOC.L28~2 · [minimax-m4 · 294000](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/chain.json) · pass · evaluated under npu/R8
- SOC.L28~3 · [deepseek-v4.1-flash · 8000](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/chain.json) · pass · evaluated under npu/R8
- SOC.L28~4 · [deepseek-v4.1-flash · 114400](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/chain.json) · pass · evaluated under npu/R8

**PnR** · Physical scope for this IP

- [PNR-model](../trace/PNR-model.md) · separate
