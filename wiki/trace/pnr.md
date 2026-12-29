# 블록 단위 P&R

[홈](../../README.md) · [전체 요구사항](index.md) · [판정 기준](../method.md)

ASAP7 예측 공정의 과거 블록 기록이다. 재검토 표시는 변경 RTL의 영향을 받는 범위다. 요구사항 매핑이 없는 블록도 보존한다.

| 블록 | 단계 | MHz | 참조 수 | 변경 영향 |
| --- | --- | --- | --- | --- |
| [ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) | clock tree | ≈ 1,066 | 33 | 재검토 |
| [hbf_link_dev](PNR-hbf_link_dev.md) | accepted | 1,002 / 748 | 22 | 기준선 |
| [hbf_route](PNR-hbf_route.md) | accepted | 1,027 / 709 | 2 | 기준선 |
| [hbf_rd_core](PNR-hbf_rd_core.md) | clock tree | ≈ 1,017 | 5 | 재검토 |
| [hbf_wr_ctl](PNR-hbf_wr_ctl.md) | accepted | 1,164 / 793 | 9 | 재검토 |
| [hbf_dat](PNR-hbf_dat.md) | clock tree | ≈ 1,082 | 22 | 재검토 |
| [hbf_blk](PNR-hbf_blk.md) | accepted | 1,094 / 738 | 17 | 기준선 |
| [hbf_mgt](PNR-hbf_mgt.md) | accepted | 1,204 / 795 | 36 | 기준선 |
| [hbf_boot](PNR-hbf_boot.md) | accepted | 1,014 / 669 | 15 | 기준선 |
| [hbf_cmd](PNR-hbf_cmd.md) | accepted | 1,826 / 1,188 | 16 | 기준선 |
| [hbf_sbreg](PNR-hbf_sbreg.md) | accepted | 1,626 / 1,099 | 3 | 기준선 |
| [hbf_base_die_ch](PNR-hbf_base_die_ch.md) | clock tree | ≈ 865 | 3 | 재검토 |
| [hbf_rd_port](PNR-hbf_rd_port.md) | accepted | 1,103 / 734 | 4 | 기준선 |
| [hbf_rd_dir](PNR-hbf_rd_dir.md) | accepted | 1,203 / 793 | 6 | 재검토 |
| [hbf_ecc_dec](PNR-hbf_ecc_dec.md) | accepted | 1,039 / 690 | 5 | 기준선 |
| [hbf_wr_dir](PNR-hbf_wr_dir.md) | accepted | 1,261 / 841 | 5 | 재검토 |
| [hbf_sync_all](PNR-hbf_sync_all.md) | accepted | 3,270 / 2,226 | 0 | 기준선 |
| [hbf_die_band (even)](PNR-hbf_die_band_even.md) | routed | ≈ 1,127 | 0 | 기준선 |
| [hbf_die_band (odd)](PNR-hbf_die_band_odd.md) | clock tree | ≈ 1,028 | 0 | 기준선 |
| [hbf_die_pins](PNR-hbf_die_pins.md) | accepted | 1,003 / 869 | 3 | 기준선 |
| [hbf_die_aon](PNR-hbf_die_aon.md) | accepted | 1,147 / 773 | 12 | 기준선 |
| [hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) | accepted | 4,123 / 2,713 | 6 | 기준선 |
| [npu_link_host](PNR-npu_link_host.md) | clock tree | ≈ 1,056 | 18 | 기준선 |
| [hbf_sbreg_host](PNR-hbf_sbreg_host.md) | accepted | 1,313 / 870 | 3 | 기준선 |
| [npu_rd_lane](PNR-npu_rd_lane.md) | clock tree | ≈ 916 | 1 | 기준선 |
| [npu_flash_end](PNR-npu_flash_end.md) | clock tree | ≈ 1,231 | 0 | 기준선 |
| [npu_hbm_end](PNR-npu_hbm_end.md) | clock tree | ≈ 1,426 | 0 | 기준선 |
| [weight_stage_ctl](PNR-weight_stage_ctl.md) | clock tree | ≈ 1,094 | 0 | 기준선 |
| [npu_mid_core](PNR-npu_mid_core.md) | clock tree | ≈ 951 | 0 | 기준선 |
| [npu_disp](PNR-npu_disp.md) | accepted | 1,139 / 779 | 2 | 기준선 |
| [npu_edge_a](PNR-npu_edge_a.md) | clock tree | ≈ 1,479 | 0 | 기준선 |
| [npu_edge_b](PNR-npu_edge_b.md) | clock tree | ≈ 1,047 | 0 | 기준선 |
| [npu_act_seg](PNR-npu_act_seg.md) | clock tree | ≈ 1,614 | 0 | 기준선 |
| [npu_spine](PNR-npu_spine.md) | clock tree |  | 0 | 기준선 |
| [npu_strip](PNR-npu_strip.md) | clock tree |  | 0 | 기준선 |
| [npu_channel](PNR-npu_channel.md) | wires drawn |  | 0 | 기준선 |
| [pe_row_fp4](PNR-pe_row_fp4.md) | accepted | 1,247 / 828 | 0 | 기준선 |
| [pe_group_fp4](PNR-pe_group_fp4.md) | accepted | 1,832 / 1,237 | 2 | 기준선 |
| [mac_tile_fp4_core](PNR-mac_tile_fp4_core.md) | clock tree | ≈ 1,109 | 0 | 기준선 |
| [swiglu_lane](PNR-swiglu_lane.md) | accepted | 1,124 / 748 | 0 | 기준선 |
| [eng_reduce](PNR-eng_reduce.md) | accepted | 1,249 / 830 | 0 | 기준선 |
| [router_top4](PNR-router_top4.md) | accepted | 1,121 / 746 | 0 | 기준선 |
| [block_topk](PNR-block_topk.md) | accepted | 1,186 / 783 | 1 | 기준선 |
| [norm_rope_unit](PNR-norm_rope_unit.md) | accepted | 1,003 / 658 | 0 | 기준선 |
| [hbm_ctrl_ram](PNR-hbm_ctrl_ram.md) | clock tree | ≈ 1,064 | 1 | 기준선 |
| [router_unit](PNR-router_unit.md) | accepted | 1,060 / 708 | 0 | 기준선 |
| [fp8_row_core](PNR-fp8_row_core.md) | accepted | 1,090 / 720 | 0 | 기준선 |
| [attn_group](PNR-attn_group.md) | clock tree | ≈ 1,012 | 0 | 기준선 |
| [attn_head](PNR-attn_head.md) | accepted | 1,041 / 700 | 1 | 기준선 |
| [attn_turn](PNR-attn_turn.md) | accepted |  | 0 | 기준선 |
| [attn_trunk](PNR-attn_trunk.md) | accepted |  | 0 | 기준선 |
| [attn_spine](PNR-attn_spine.md) | accepted |  | 0 | 기준선 |
| [attn_tile](PNR-attn_tile.md) | wires drawn |  | 3 | 기준선 |

## 개별 배선 결과가 없는 범위

- [PNR-media](PNR-media.md) · 코어 NAND 실물과 모델의 경계. 공급사·공정 증거가 필요하다.

- [PNR-package](PNR-package.md) · 다이·패키지 또는 보드 수준의 물리 검증이 필요하다.

- [PNR-system](PNR-system.md) · 통합 설계와 전체 경로의 판정이 필요하다.

- [PNR-software](PNR-software.md) · 펌웨어·제어 경로를 하드웨어와 함께 검증해야 한다.

- [PNR-model](PNR-model.md) · 모델 평가다. 개별 게이트 배치와 연결하지 않는다.

- [PNR-optional](PNR-optional.md) · 보류 기능이다. 범위 확정과 구현 근거가 필요하다.

- [PNR-missing](PNR-missing.md) · 해당 기능에 대해 확정한 물리 블록이나 배선 결과가 없다.

- [PNR-phy](PNR-phy.md) · 실물 PHY와 링크의 전기 측정이 필요하다.
