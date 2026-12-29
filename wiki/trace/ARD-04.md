# Keep the NPU supplied with data

`ARD-04` · [Guide](../guide.md) · [Design status](../../index.html)

Check that the same hardware and firmware can run the target models and keep up with their memory traffic.

SoC requirement · [SOC-04](SOC-04.md)

## Can one NPU configuration run both target models correctly and on time?

A model change should require new weights and settings without rebuilding the chip or the controller firmware. Each engine and memory path must keep up when traffic overlaps.

**Source references** · [soc.md L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L21) · [soc.md L23](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L23) · [soc.md L28](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L28) · [soc.md L29](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L29) · [soc.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L33) · [npu_hbf_design.md L9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md#L9)

### Operating conditions

Use MiniMax M4 and DeepSeek-V4.1-Flash. Compare the same RTL parameters and firmware binary, with distinct model inputs. Treat chain-model utilization, bench throughput and a complete inference run as separate results.

### What must pass

Run both models against versioned references. Check layer outputs, issue deadlines and the 99th percentile of memory latency under contention. Replay a step after a recoverable page fault and require a bit-for-bit match with the clean run.

### Firmware responsibilities

Log the firmware digest, model descriptor, engine settings, layer issue cycles, busy time and step identifier. Pair each result with its reference run and the same input batch.

### What remains open

Populate the missing engine settings in the M4 and V4.1 run tables. The two reduced workloads and the R8 chain-model result leave the full workload review open.

## From the SoC to the physical blocks

23 requirements across 3 subsystems · 1 blocked · 1 model only · 21 need evidence

**Blocked reviews** · [npu/R3](V-npu-R3.md)

Each subsystem has one example below. Open it for its full IP list, test evidence and layout history.

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-EXEC · Expert and attention engines](SS-EXEC.md) | [soc.md L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L21) · [soc.md L24](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L24) | [npu/R1](IP-npu-R1.md) | Each channel reaches at least 191.5 GB/s for M4 and 191.3 GB/s for V4.1-Flash in this bench. Every checked output matches the reference. | [Needs evidence](V-npu-R1.md) | [npu_disp](PNR-npu_disp.md) · Block accepted<br>[pe_group_fp4](PNR-pe_group_fp4.md) · Block accepted<br>[system](PNR-system.md) · Separate scope |
| [SS-NOC · Memory traffic](SS-NOC.md) | [soc.md L29](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L29) · [soc.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L30) | [npu/R10](IP-npu-R10.md) | The 99th percentile stays within 600 cycles for attention and 400 for matrix work without ring traffic. Under peak contention it stays within 1,800 cycles. | [Needs evidence](V-npu-R10.md) | [system](PNR-system.md) · Separate scope |
| [SS-FW · NPU firmware](SS-FW.md) | [soc.md L23](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L23) · [soc.md L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L33) | [npu/R16](IP-npu-R16.md) | Each issue takes at most 150 cycles and CPU utilization stays at or below 50% in the measured interval. No layer is skipped or repeated. | [Needs evidence](V-npu-R16.md) | [software](PNR-software.md) · Separate scope |

### All physical targets

An IP can use several targets. The recorded stage applies to the reviewed block configuration. Open a target for the original report or the scope of its separate review.

| Target | Place and route | Linked IPs | Reason to review again |
| --- | --- | --- | --- |
| [model](PNR-model.md) | Separate scope | 2 | — |
| [package](PNR-package.md) | Separate scope | 1 | — |
| [software](PNR-software.md) | Separate scope | 8 | — |
| [system](PNR-system.md) | Separate scope | 11 | — |
| [attn_head](PNR-attn_head.md) | Block accepted | 1 | — |
| [attn_tile](PNR-attn_tile.md) | Wires drawn | 3 | — |
| [block_topk](PNR-block_topk.md) | Block accepted | 1 | — |
| [hbm_ctrl_ram](PNR-hbm_ctrl_ram.md) | Clock tree | 1 | — |
| [npu_disp](PNR-npu_disp.md) | Block accepted | 2 | — |
| [npu_rd_lane](PNR-npu_rd_lane.md) | Clock tree | 1 | — |
| [pe_group_fp4](PNR-pe_group_fp4.md) | Block accepted | 2 | — |

Related goals · [ARD-01](ARD-01.md) · [ARD-03](ARD-03.md) · [ARD-06](ARD-06.md)

[All architecture goals](../ARD.md) · [Dashboard](../../index.html#arch/ARD-04)

## 설계 기록 · NPU 실행과 메모리 시스템

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

동일한 하드웨어와 펌웨어로 여러 모델의 전문가 연산과 어텐션을 실행한다.

## 근거

docs/design/soc.md §2의 R1~R23

## 배정된 SoC 요구사항

[SOC-04](SOC-04.md) · 모델별 형상·메모리 사용률·지연 조건과 온칩 네트워크 처리량을 충족하고, 재실행 시 데이터와 제어 순서를 보존한다.

## 검토 조건

대체 블록이나 체인 모델로 얻은 결과의 적용 범위를 명시한다. 전체 칩 부하와 펌웨어를 결합한 시험을 분리한다.
