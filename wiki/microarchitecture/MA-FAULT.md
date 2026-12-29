# Package fault containment

[All plans](index.md) · [MA-FAULT in the dashboard](../../index.html#ma/MA-FAULT) · Draft · Revision `0569c88c5bce`

## Micro Architecture Planning

**Interface** · Channel status, step control and firmware

Propagate stack, channel and failing operation to the requester. Isolate a failed stack before replaying work.

**Control, limits and open checks** · Inject page loss and simultaneous link drops. Require a terminal disposition for each outstanding transfer.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/soc.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-nand-N30

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-nand-N30](../trace/IP-nand-N30.md) → **MA-FAULT** · shared · SS-FAULT

[nand/N30 · Read the right copy when a page moves](../sdd/NAND.md#ip-nand-n30)

If a page moves during a retry, keep reading the same version or restart safely. Never report a healthy page as lost or return data from another version.

Other plans · [MA-READ-RETRY](MA-READ-RETRY.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_blk_look.sv L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_look.sv#L72) · [rtl/hbf/hbf_rd_plane.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L170)

**Verification** · [V-nand-N30](../trace/V-nand-N30.md) · blocked · 0/2 criteria passed · 0 evidence records · [Revalidation · required](../../sdd.html#nand/N30)

**KV260** · K26-RETRY · [Scenario · physical log](../../runs/2026-12-29-retry/fpga/board.log) · Checked the host retry state after four invalidations covering the same page, a neighbour, the same block and a different block. Still open · The replacement payload was checked over 64 beats in simulation. Exercise a real move and compare the payload on hardware. · [Timing](../../runs/2026-12-29-retry/fpga/timing.rpt)

**PnR** · Physical scope for this IP

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

- [PNR-hbf_rd_dir](../trace/PNR-hbf_rd_dir.md) · accepted · [Historical accepted · hbf_rd_dir_asap7_900_PL_LG7NP_Q0LAT_Q0_cg_hard_p3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L55) · The read plane now handles retries and read ownership differently. · FF Setup open (cloud_local_both_ff) / SS Setup open (cloud_local_both_ss)

- [PNR-hbf_wr_ctl](../trace/PNR-hbf_wr_ctl.md) · accepted · [Historical accepted · hbf_wr_ctl_asap7_1000_cg_v2_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L41) · Check the write directory connections and timing.

- [PNR-hbf_wr_dir](../trace/PNR-hbf_wr_dir.md) · accepted · [Historical accepted · hbf_wr_dir_asap7_900_cg_hard_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L57) · The signal that confirms a mapping update has changed.

Design mapping

- `rtl/hbf/hbf_blk_look.sv` → hbf_blk (enclosing)
- `rtl/hbf/hbf_rd_plane.sv` → hbf_rd_core (enclosing)

### IP-npu-R19

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R19](../trace/IP-npu-R19.md) → **MA-FAULT** · primary · SS-FAULT

[npu/R19 · Replay a step after losing a flash page](../sdd/NPU.md#ip-npu-r19)

Log the lost page, recover the data and replay the step. Compare the output bit for bit with the original run.

**RTL Implementation** · partial · [rtl/hbf_rd_lane_ctl.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf_rd_lane_ctl.sv#L1)

**Verification** · [V-npu-R19](../trace/V-npu-R19.md) · gap · 0/3 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R19)

**PnR** · Physical scope for this IP

- [PNR-npu_rd_lane](../trace/PNR-npu_rd_lane.md) · clock tree · [Historical clock tree · npu_rd_lane_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L76)

- [PNR-software](../trace/PNR-software.md) · separate

### IP-sys-S31

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S31](../trace/IP-sys-S31.md) → **MA-FAULT** · shared · SS-FAULT

[sys/S31 · Resolve pending DMA transfers after link loss](../sdd/SYS.md#ip-sys-s31)

Drop the link partway through a transfer and check that firmware can tell which data was committed.

Other plans · [MA-DMA](MA-DMA.md) · [MA-HOST](MA-HOST.md)

**RTL Implementation** · partial · [rtl/soc/chan_dma.sv L192](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/chan_dma.sv#L192)

**Verification** · [V-sys-S31](../trace/V-sys-S31.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S31)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate

### IP-sys-S34

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S34](../trace/IP-sys-S34.md) → **MA-FAULT** · primary · SS-FAULT

[sys/S34 · Isolate a failed stack](../sdd/SYS.md#ip-sys-s34)

Take one stack offline, report its state and measure which operations can still run on the remaining stacks.

**RTL Implementation** · partial · [rtl/hbf/hbf_base_die.sv L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L19) · [rtl/soc/mem_end.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L97)

**Verification** · [V-sys-S34](../trace/V-sys-S34.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S34)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate

### IP-sys-S35

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S35](../trace/IP-sys-S35.md) → **MA-FAULT** · primary · SS-FAULT

[sys/S35 · Carry errors back from all 64 channels](../sdd/SYS.md#ip-sys-s35)

Inject a fault on each channel and verify that the host receives the right source, address and status.

**RTL Implementation** · partial · [rtl/soc/eng_adapter.sv L121](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter.sv#L121)

**Verification** · [V-sys-S35](../trace/V-sys-S35.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S35)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate

### IP-ucie-971

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-971](../trace/IP-ucie-971.md) → **MA-FAULT** · shared · SS-FAULT

[ucie/971 · Recover when either end of the link disconnects](../sdd/UCIe.md#ip-ucie-971)

Drop each end in turn. Both partners must report the disconnect and resume without accepting stale data.

Other plans · [MA-LINK-STATE](MA-LINK-STATE.md)

**RTL Implementation** · full · [rtl/link/hbf_link_cfg.sv L140](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L140) · [rtl/ucie/ucie_adapter_lsm.sv L119](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L119)

**Verification** · [V-ucie-971](../trace/V-ucie-971.md) · pass · 1/1 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/971)

- clause/ucie_971 · [link_error](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/971
- clause/ucie_971 · [link_lost/state=0](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/971
- clause/ucie_971 · [link_lost/state=10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/971
- clause/ucie_971 · [link_lost/state=12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/971
- clause/ucie_971 · [link_lost/state=9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/971
- clause/ucie_971 · [partner_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/971

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · clock tree · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

Design mapping

- `rtl/ucie/ucie_adapter_lsm.sv` → ucie_adapter_wrap (enclosing)
