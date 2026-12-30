# HBF base die

[Package](index.md) · [Explore the die](../../physical.html#die/base) · [All stages](stages.csv)

**28,031,056 cells per die** · 4 copies · 175.6 mm² outline per die. Only the block’s own standard cells enter the sum.

| Function | Cells per die | Package cells |
|---|---:|---:|
| Read and ECC | 12,416,688 | 49,666,752 |
| Vertical I/O registers | 5,504,000 | 22,016,000 |
| Link and routing | 4,213,808 | 16,855,232 |
| Channel control | 2,846,752 | 11,387,008 |
| Write and data path | 2,599,824 | 10,399,296 |
| Shared control and wiring | 449,984 | 1,799,936 |

## Counted blocks

| Block | Stage | Cells each | Copies | Die subtotal | Leaf macros each | Inputs | Trace |
|---|---|---:|---:|---:|---:|---|---|
| [hbf_die_pins](../trace/PNR-hbf_die_pins.md) | accepted | [43,000](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_die_pins_asap7_1000_cg_hard_e1/6_report.json) | 128 | 5,504,000 | 0 | Matched | [PPA](../../physical.html#block/hbf_die_pins) |
| [hbf_ecc_dec](../trace/PNR-hbf_ecc_dec.md) | accepted | [83,780](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_ecc_dec_asap7_900_TAG_W7_cg_hard_d2/6_report.json) | 64 | 5,361,920 | 0 | Matched | [PPA](../../physical.html#block/hbf_ecc_dec) |
| [hbf_rd_port](../trace/PNR-hbf_rd_port.md) | accepted | [42,707](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_rd_port_asap7_900_PL_LG7XD3_cg_hard_p3/6_report.json) | 64 | 2,733,248 | 0 | Changed | [PPA](../../physical.html#block/hbf_rd_port) |
| [hbf_rd_core](../trace/PNR-hbf_rd_core.md) | clock tree | [157,703](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_rd_core_asap7_1000_cg_c3/4_1_cts.json) | 16 | 2,523,248 | 44 | Changed | [PPA](../../physical.html#block/hbf_rd_core_c3) |
| [hbf_link_dev](../trace/PNR-hbf_link_dev.md) | accepted | [127,542](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1/6_report.json) | 16 | 2,040,672 | 57 | Matched | [PPA](../../physical.html#block/hbf_link_dev) |
| [hbf_rd_dir](../trace/PNR-hbf_rd_dir.md) | accepted | [28,098](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_rd_dir_asap7_900_PL_LG7NP_Q0LAT_Q0_cg_hard_p3/6_report.json) | 64 | 1,798,272 | 0 | Matched | [PPA](../../physical.html#block/hbf_rd_dir) |
| [hbf_dat](../trace/PNR-hbf_dat.md) | clock tree | [98,004](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_dat_asap7_1000_cg_v4/4_1_cts.json) | 16 | 1,568,064 | 11 | Changed | [PPA](../../physical.html#block/hbf_dat) |
| [hbf_route](../trace/PNR-hbf_route.md) | accepted | [75,395](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_route_asap7_900_cg_hard/6_report.json) | 16 | 1,206,320 | 0 | Matched | [PPA](../../physical.html#block/hbf_route) |
| [hbf_base_die_ch](../trace/PNR-hbf_base_die_ch.md) | clock tree | [75,346](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_base_die_ch_asap7_1000_STAGES0_t5/4_1_cts.json) | 16 | 1,205,536 | 0 | Matched | [PPA](../../physical.html#block/hbf_base_die_ch) |
| [ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) | clock tree | [60,426](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard/4_1_cts.json) | 16 | 966,816 | 16 | Matched | [PPA](../../physical.html#block/ucie_adapter_wrap) |
| [hbf_wr_dir](../trace/PNR-hbf_wr_dir.md) | accepted | [41,558](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_wr_dir_asap7_900_cg_hard_v4/6_report.json) | 16 | 664,928 | 0 | Matched | [PPA](../../physical.html#block/hbf_wr_dir) |
| [hbf_boot](../trace/PNR-hbf_boot.md) | accepted | [40,715](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_boot_asap7_900_cg_hard/6_report.json) | 16 | 651,440 | 0 | Matched | [PPA](../../physical.html#block/hbf_boot) |
| [hbf_mgt](../trace/PNR-hbf_mgt.md) | accepted | [31,568](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_mgt_asap7_900_cg_hard_e1/6_report.json) | 16 | 505,088 | 1 | Changed | [PPA](../../physical.html#block/hbf_mgt) |
| [hbf_blk](../trace/PNR-hbf_blk.md) | accepted | [30,293](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_blk_asap7_1000_cg_v3/6_report.json) | 16 | 484,688 | 15 | Changed | [PPA](../../physical.html#block/hbf_blk) |
| [hbf_wr_ctl](../trace/PNR-hbf_wr_ctl.md) | accepted | [22,927](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_wr_ctl_asap7_1000_cg_v2_e1/6_report.json) | 16 | 366,832 | 12 | Matched | [PPA](../../physical.html#block/hbf_wr_ctl) |
| [hbf_die_band (even)](../trace/PNR-hbf_die_band_even.md) | routed | [54,222](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_die_band_asap7_1000_ODD0_hard_v2/5_1_grt.json) | 4 | 216,888 | 0 | Matched | [PPA](../../physical.html#block/hbf_die_band0) |
| [hbf_die_band (odd)](../trace/PNR-hbf_die_band_odd.md) | clock tree | [53,963](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_die_band_asap7_1000_ODD1_hard/4_1_cts.json) | 4 | 215,852 | 0 | Matched | [PPA](../../physical.html#block/hbf_die_band1) |
| [hbf_die_aon](../trace/PNR-hbf_die_aon.md) | accepted | [17,244](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/0b531130a97d41810705c6c79a2b1548ed535fce/results/layout_runs/hbf_die_aon_asap7_5000_cg_hard_e1/6_report.json) | 1 | 17,244 | 0 | Changed | [PPA](../../physical.html#block/hbf_die_aon) |

## Outside the totals

The requirement links below are suggestions for reviewing coverage. Area budgets can contain RAM.

| Planned scope | Copies | Budget per unit | Review candidate |
|---|---:|---:|---|
| Self test | 1 | Unknown | [need/admin_bist](../../sdd.html#need/admin_bist) · [MA-BIST](../microarchitecture/MA-BIST.md) |
| Processor with its memory | 1 | 0.0711 mm² | [need/firmware](../../sdd.html#need/firmware) · [MA-UPDATE](../microarchitecture/MA-UPDATE.md) |
| Test port (IEEE 1500, direct access) | 1 | Unknown | [sys/S15](../../sdd.html#sys/S15) · [MA-TEST](../microarchitecture/MA-TEST.md) |
