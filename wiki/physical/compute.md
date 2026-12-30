# NPU compute die

[Package](index.md) · [Explore the die](../../physical.html#die/compute) · [All stages](stages.csv)

**686,868,742 cells per die** · 2 copies · 858.0 mm² outline per die. Only the block’s own standard cells enter the sum.

| Function | Cells per die | Package cells |
|---|---:|---:|
| Expert FP4 | 328,373,632 | 656,747,264 |
| Attention FP8 | 314,995,392 | 629,990,784 |
| Activation storage | 16,977,152 | 33,954,304 |
| Flash interface | 11,775,392 | 23,550,784 |
| Channel data and control | 9,680,070 | 19,360,140 |
| HBM interface | 5,067,104 | 10,134,208 |

## Counted blocks

| Block | Stage | Cells each | Copies | Die subtotal | Leaf macros each | Inputs | Trace |
|---|---|---:|---:|---:|---:|---|---|
| [pe_row_fp4](../trace/PNR-pe_row_fp4.md) | accepted | [38,452](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/pe_row_fp4_asap7_800_cg_hard_v2/6_report.json) | 8,192 | 314,998,784 | 0 | Changed | [PPA](../../physical.html#block/pe_row_fp4) |
| [fp8_row_core](../trace/PNR-fp8_row_core.md) | accepted | [27,576](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/fp8_row_core_asap7_900_cg_hard/6_report.json) | 8,192 | 225,902,592 | 0 | Matched | [PPA](../../physical.html#block/fp8_row_core) |
| [attn_group](../trace/PNR-attn_group.md) | clock tree | [73,915](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/attn_group_asap7_1000_cg/4_1_cts.json) | 1,024 | 75,688,960 | 64 | Matched | [PPA](../../physical.html#block/attn_group) |
| [npu_act_seg](../trace/PNR-npu_act_seg.md) | clock tree | [66,317](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/npu_act_seg_asap7_1000_cg/4_1_cts.json) | 256 | 16,977,152 | 32 | Matched | [PPA](../../physical.html#block/npu_act_seg) |
| [npu_rd_lane](../trace/PNR-npu_rd_lane.md) | clock tree | [49,150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/npu_rd_lane_asap7_1000_cg/4_1_cts.json) | 128 | 6,291,200 | 4 | Matched | [PPA](../../physical.html#block/npu_rd_lane) |
| [pe_group_fp4](../trace/PNR-pe_group_fp4.md) | accepted | [22,125](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/pe_group_fp4_asap7_1000_v2/6_report.json) | 256 | 5,664,000 | 0 | Matched | [PPA](../../physical.html#block/pe_group_fp4) |
| [attn_head](../trace/PNR-attn_head.md) | accepted | [79,004](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/attn_head_asap7_1000_cg/6_report.json) | 64 | 5,056,256 | 67 | Matched | [PPA](../../physical.html#block/attn_head) |
| [attn_spine](../trace/PNR-attn_spine.md) | accepted | [8,249](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/attn_spine_asap7_1000_cg/6_report.json) | 512 | 4,223,488 | 0 | Matched | [PPA](../../physical.html#block/attn_spine) |
| [hbm_ctrl_ram](../trace/PNR-hbm_ctrl_ram.md) | clock tree | [131,958](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/tools/block_status/stages.json) | 32 | 4,222,656 | 96 | Unknown | [PPA](../../physical.html#block/hbm_ctrl_ram) |
| [attn_turn](../trace/PNR-attn_turn.md) | accepted | [7,765](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/attn_turn_asap7_1000_cg_e1/6_report.json) | 512 | 3,975,680 | 0 | Matched | [PPA](../../physical.html#block/attn_turn) |
| [mac_tile_fp4_core](../trace/PNR-mac_tile_fp4_core.md) | clock tree | [55,315](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/mac_tile_fp4_core_asap7_1000_ROWS32XA_W12/4_1_cts.json) | 64 | 3,540,160 | 0 | Unknown | [PPA](../../physical.html#block/mac_tile_fp4_core) |
| [swiglu_lane](../trace/PNR-swiglu_lane.md) | accepted | [23,706](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/swiglu_lane_asap7_900_cg_hard/6_report.json) | 128 | 3,034,368 | 0 | Matched | [PPA](../../physical.html#block/swiglu_lane) |
| [weight_stage_ctl](../trace/PNR-weight_stage_ctl.md) | clock tree | [83,132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/weight_stage_ctl_asap7_900_cg_hard/4_1_cts.json) | 32 | 2,660,224 | 0 | Matched | [PPA](../../physical.html#block/weight_stage_ctl) |
| [npu_mid_core](../trace/PNR-npu_mid_core.md) | clock tree | [74,023](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/npu_mid_core_asap7_1000_cg/4_1_cts.json) | 32 | 2,368,736 | 0 | Matched | [PPA](../../physical.html#block/npu_mid_core) |
| [npu_link_host](../trace/PNR-npu_link_host.md) | clock tree | [71,237](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/npu_link_host_asap7_1000_cg/4_1_cts.json) | 32 | 2,279,584 | 0 | Matched | [PPA](../../physical.html#block/npu_link_host) |
| [ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) | clock tree | [60,426](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard/4_1_cts.json) | 32 | 1,933,632 | 16 | Matched | [PPA](../../physical.html#block/ucie_adapter_wrap) |
| [npu_edge_b](../trace/PNR-npu_edge_b.md) | clock tree | [51,320](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/npu_edge_b_asap7_1000_cg/4_1_cts.json) | 32 | 1,642,240 | 35 | Matched | [PPA](../../physical.html#block/npu_edge_b) |
| [npu_spine](../trace/PNR-npu_spine.md) | clock tree | [48,758](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/npu_spine_asap7_1000_cg/4_1_cts.json) | 32 | 1,560,256 | 0 | Matched | [PPA](../../physical.html#block/npu_spine) |
| [npu_edge_a](../trace/PNR-npu_edge_a.md) | clock tree | [43,526](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/npu_edge_a_asap7_1000_cg/4_1_cts.json) | 32 | 1,392,832 | 31 | Matched | [PPA](../../physical.html#block/npu_edge_a) |
| [npu_flash_end](../trace/PNR-npu_flash_end.md) | clock tree | [39,718](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/npu_flash_end_asap7_1000_cg/4_1_cts.json) | 32 | 1,270,976 | 0 | Changed | [PPA](../../physical.html#block/npu_flash_end) |
| [eng_reduce](../trace/PNR-eng_reduce.md) | accepted | [35,510](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/eng_reduce_asap7_900_cg_hard/6_report.json) | 32 | 1,136,320 | 0 | Matched | [PPA](../../physical.html#block/eng_reduce) |
| [npu_hbm_end](../trace/PNR-npu_hbm_end.md) | clock tree | [26,389](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/npu_hbm_end_asap7_1000_cg/4_1_cts.json) | 32 | 844,448 | 24 | Matched | [PPA](../../physical.html#block/npu_hbm_end) |
| [attn_trunk](../trace/PNR-attn_trunk.md) | accepted | [2,319](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/attn_trunk_asap7_1000_cg_v2/6_report.json) | 64 | 148,416 | 0 | Matched | [PPA](../../physical.html#block/attn_trunk) |
| [npu_disp](../trace/PNR-npu_disp.md) | accepted | [27,891](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/npu_disp_asap7_1000_cg_e1/6_report.json) | 2 | 55,782 | 7 | Matched | [PPA](../../physical.html#block/npu_disp) |
| [attn_tile](../trace/PNR-attn_tile.md) | wires drawn | [0](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/attn_tile_asap7_1000_cg/6_report.json) | 64 | 0 | 0 | Unknown | [PPA](../../physical.html#block/attn_tile) |
| [npu_channel](../trace/PNR-npu_channel.md) | wires drawn | [0](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/npu_channel_asap7_1000_cg/6_report.json) | 32 | 0 | 0 | Unknown | [PPA](../../physical.html#block/npu_channel) |
| [npu_strip](../trace/PNR-npu_strip.md) | clock tree | [0](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/npu_strip_asap7_1000_cg/2_1_floorplan.json) | 32 | 0 | 0 | Matched | [PPA](../../physical.html#block/npu_strip) |

## Outside the totals

The requirement links below are suggestions for reviewing coverage. Area budgets can contain RAM.

| Planned scope | Copies | Budget per unit | Review candidate |
|---|---:|---:|---|
| Bridge to the other compute die | 1 | 0.1 mm² | [npu/R12](../../sdd.html#npu/R12) · [MA-BRIDGE](../microarchitecture/MA-BRIDGE.md) |
| RISC-V controller | 1 | 0.093 mm² | [npu/R16](../../sdd.html#npu/R16) · [MA-ISSUE](../microarchitecture/MA-ISSUE.md) |
| DMA with the write path, and the store of the down results | 32 | 0.039 mm² | [sys/S31](../../sdd.html#sys/S31) · [MA-DMA](../microarchitecture/MA-DMA.md) |
| Memory port, far HBM stack | 16 | 0.383 mm² | [npu/R11](../../sdd.html#npu/R11) · [MA-MEM](../microarchitecture/MA-MEM.md) |
| Host link, its end on the die | 1 | 0.1 mm² | [npu/R22](../../sdd.html#npu/R22) · [MA-HOST](../microarchitecture/MA-HOST.md) |
| Near end at the near HBM stack | 16 | 0.203 mm² | [npu/R2](../../sdd.html#npu/R2) · [MA-MEM](../microarchitecture/MA-MEM.md) |
| Memory port in the mesh, near HBM stack | 16 | 0.31 mm² | [npu/R10](../../sdd.html#npu/R10) · [MA-MEM](../microarchitecture/MA-MEM.md) |
| Activation store with engine adapter | 2 | 1.701 mm² | [npu/R1](../../sdd.html#npu/R1) · [MA-WEIGHT](../microarchitecture/MA-WEIGHT.md) |
| Mesh router, engine port, general mode, scan and lists of an attention tile | 64 | 0.3108 mm² | [npu/R9](../../sdd.html#npu/R9) · [MA-MEM](../microarchitecture/MA-MEM.md) |
| Vector tile | 8 | 1.56 mm² | [npu/R6](../../sdd.html#npu/R6) · [MA-VECTOR](../microarchitecture/MA-VECTOR.md) |
