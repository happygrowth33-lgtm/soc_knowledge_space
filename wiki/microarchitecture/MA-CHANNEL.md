# Channel partitioning

[All plans](index.md) · [MA-CHANNEL in the dashboard](../../index.html#ma/MA-CHANNEL) · Draft · Revision `5e23a820f7c7`

## Micro Architecture Planning

**Interface** · HBF stack ingress

Dispatch commands to independent channel state. Read geometry and speed grade from the selected channel.

**Control, limits and open checks** · At grade 3 check all 16 channels over one interval at 192 GB/s per channel. Count completed bytes only.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_channel.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-channels

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-IO](../trace/SS-IO.md) → [IP-hbf-channels](../trace/IP-hbf-channels.md) → **MA-CHANNEL** · primary · SS-CHANNEL

[need/channels · Keep all 16 channels independent](../sdd/HBF.md#ip-hbf-channels)

Run all 16 channels together. Changing one clock or resetting one channel must leave the other channels’ data and state intact.

**RTL Implementation** · full · [rtl/hbf/hbf_base_die.sv L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L19) · [rtl/hbf/hbf_base_die.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L170)

**Verification** · [V-hbf-channels](../trace/V-hbf-channels.md) · gap · 1/6 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#need/channels)

- clause/channels_625 · [test/tb/hbf_die/test_rst.py::test_rst_types](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/channels

**PnR** · Physical scope for this IP

- [PNR-hbf_base_die_ch](../trace/PNR-hbf_base_die_ch.md) · clock tree · [Historical clock tree · hbf_base_die_ch_asap7_1000_STAGES0_t5](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L48) · Repeat the integration test after changes to the read and write paths.

- [PNR-hbf_base_die_fdi](../trace/PNR-hbf_base_die_fdi.md) · accepted · [Historical accepted · hbf_base_die_fdi_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L68)

- [PNR-system](../trace/PNR-system.md) · separate

### IP-hbf-geometry

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-IO](../trace/SS-IO.md) → [IP-hbf-geometry](../trace/IP-hbf-geometry.md) → **MA-CHANNEL** · primary · SS-CHANNEL

[need/geometry · Report the actual flash layout](../sdd/HBF.md#ip-hbf-geometry)

Compare the reported die, plane, block and page counts with the address decoder. Probe the first and last addresses of each region.

**RTL Implementation** · full · [rtl/hbf/hbf_base_die.sv L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L19) · [rtl/hbf/hbf_csr_regs.sv L105](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L105)

**Verification** · [V-hbf-geometry](../trace/V-hbf-geometry.md) · gap · 1/3 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#need/geometry)

- clause/geometry_2562 · [test/tb/hbf_csr/test_regs.py::after_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/geometry

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)

### IP-hbf-grades

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-IO](../trace/SS-IO.md) → [IP-hbf-grades](../trace/IP-hbf-grades.md) → **MA-CHANNEL** · primary · SS-CHANNEL

[need/grades · Select a supported link speed](../sdd/HBF.md#ip-hbf-grades)

Check 8, 16 and 32 GT/s and the supported combinations of one, two or four AXI ports per channel. Reject configurations the device does not advertise.

**RTL Implementation** · partial · [rtl/hbf/hbf_csr_regs.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L132) · [rtl/link/hbf_link_dev.sv L42](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_dev.sv#L42)

**Verification** · [V-hbf-grades](../trace/V-hbf-grades.md) · gap · 1/6 criteria passed · 3 evidence records · [Revalidation · unchanged](../../sdd.html#need/grades)

- clause/grades_2976 · [test/tb/hbf_csr/test_regs.py::after_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/grades
- clause/grades_2976 · [test/tb/hbf_csr/test_regs.py::every_bit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/grades
- clause/grades_2976 · [test/tb/hbf_csr/test_regs.py::settings_reach_their_places](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/grades

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)
- `rtl/link/hbf_link_dev.sv` → hbf_link_dev (block)

### IP-hbf-rate

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-IO](../trace/SS-IO.md) → [IP-hbf-rate](../trace/IP-hbf-rate.md) → **MA-CHANNEL** · primary · SS-CHANNEL

[need/rate · Sustain 3.072 TB/s from one HBF stack](../sdd/HBF.md#ip-hbf-rate)

At speed grade 3, all 16 channels must deliver at least 192 GB/s each. Measure them over the same interval and count each completed byte once.

Other plans · [MA-WEIGHT](MA-WEIGHT.md)

**RTL Implementation** · full · [rtl/hbf/hbf_base_die.sv L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L19) · [rtl/hbf/hbf_rd_core.sv L294](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_core.sv#L294) · [rtl/link/hbf_link_dev.sv L42](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_dev.sv#L42)

**Verification** · [V-hbf-rate](../trace/V-hbf-rate.md) · gap · 0/4 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#need/rate)

**PnR** · Physical scope for this IP

- [PNR-hbf_base_die_ch](../trace/PNR-hbf_base_die_ch.md) · clock tree · [Historical clock tree · hbf_base_die_ch_asap7_1000_STAGES0_t5](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L48) · Repeat the integration test after changes to the read and write paths.

- [PNR-hbf_base_die_fdi](../trace/PNR-hbf_base_die_fdi.md) · accepted · [Historical accepted · hbf_base_die_fdi_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L68)

- [PNR-system](../trace/PNR-system.md) · separate

Design mapping

- `rtl/hbf/hbf_rd_core.sv` → hbf_rd_core (block)
- `rtl/link/hbf_link_dev.sv` → hbf_link_dev (block)

### IP-hbf-types

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-hbf-types](../trace/IP-hbf-types.md) → **MA-CHANNEL** · primary · SS-CHANNEL

[need/types · Send each command to the right destination](../sdd/HBF.md#ip-hbf-types)

Use AxUSER to distinguish flash, scratchpad and management requests. Return the correct type and report unsupported values.

Other plans · [MA-ADMIN](MA-ADMIN.md) · [MA-LINK-DATA](MA-LINK-DATA.md) · [MA-READ-AXI](MA-READ-AXI.md) · [MA-WR-COLLECT](MA-WR-COLLECT.md)

**RTL Implementation** · full · [rtl/hbf/hbf_route.sv L270](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_route.sv#L270) · [rtl/hbf/hbf_route.sv L386](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_route.sv#L386) · [rtl/hbf/hbf_wr_ans.sv L389](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_ans.sv#L389)

**Verification** · [V-hbf-types](../trace/V-hbf-types.md) · gap · 6/7 criteria passed · 7 evidence records · [Revalidation · unchanged](../../sdd.html#need/types)

- clause/types_1379 · [test/tb/hbf_csr/test_route.py::flash_alone](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/types
- clause/types_1380 · [test/tb/hbf_csr/test_cmd.py::unknown](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/types
- clause/types_1381 · [test/tb/hbf_csr/test_route.py::mixed](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/types
- clause/types_1382 · [test/tb/hbf_csr/test_cmd.py::unknown](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/types
- clause/types_1388 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/types
- clause/types_1414 · [test/tb/hbf_wr/test_hbf_wr.py::fields](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/types

**PnR** · Physical scope for this IP

- [PNR-hbf_route](../trace/PNR-hbf_route.md) · accepted · [Historical accepted · hbf_route_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L39)

- [PNR-hbf_wr_ctl](../trace/PNR-hbf_wr_ctl.md) · accepted · [Historical accepted · hbf_wr_ctl_asap7_1000_cg_v2_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L41) · Check the write directory connections and timing.

Design mapping

- `rtl/hbf/hbf_route.sv` → hbf_route (block)
- `rtl/hbf/hbf_wr_ans.sv` → hbf_wr_ctl (enclosing)

### IP-hbf-ucie

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-hbf-ucie](../trace/IP-hbf-ucie.md) → **MA-CHANNEL** · shared · SS-CHANNEL

[need/ucie · Keep AXI traffic intact across UCIe](../sdd/HBF.md#ip-hbf-ucie)

Both ends must agree on the HBF profile, handle backpressure and recover from link errors without losing, duplicating or misrouting data.

Other plans · [MA-LINK-DATA](MA-LINK-DATA.md)

**RTL Implementation** · partial · [rtl/link/hbf_link_cfg.sv L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L129) · [rtl/link/hbf_link_tx.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_tx.sv#L118) · [rtl/ucie/ucie_adapter_tx.sv L205](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_tx.sv#L205)

**Verification** · [V-hbf-ucie](../trace/V-hbf-ucie.md) · blocked · 8/13 criteria passed · 38 evidence records · [Revalidation · required](../../sdd.html#need/ucie)

- clause/ucie_1004 · [bring_up](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/1004
- clause/ucie_1004 · [garbled_capabilities](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/1004
- clause/ucie_1004 · [no_answer](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/1004
- clause/ucie_1004 · [sideband_losses](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/1004
- clause/ucie_1014 · [crc_strength](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/1014
- clause/ucie_1014 · [every_bit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/1014
- clause/ucie_1014 · [reference](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/1014
- clause/ucie_1064 · [starts](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/1064
- clause/ucie_1314 · [equal_low_ids](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/1314
- clause/ucie_1314 · [page_in_single_writes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/1314
- clause/ucie_1314 · [retrain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/1314
- clause/ucie_1314 · [same_id_in_order](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/1314
- clause/ucie_3357 · [blocked_channel/stuck=ar_pm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/3357
- clause/ucie_3357 · [blocked_channel/stuck=aw_pm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/3357
- clause/ucie_3357 · [blocked_channel/stuck=b_pm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/3357
- clause/ucie_3357 · [blocked_channel/stuck=r_pm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/3357
- clause/ucie_3357 · [blocked_channel/stuck=w_pm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/3357
- clause/ucie_3357 · [blocked_port](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/3357
- clause/ucie_971 · [link_error](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/971
- clause/ucie_971 · [link_lost/state=0](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/971
- clause/ucie_971 · [link_lost/state=10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/971
- clause/ucie_971 · [link_lost/state=12](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/971
- clause/ucie_971 · [link_lost/state=9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/971
- clause/ucie_971 · [partner_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/971
- clause/ucie_995 · [bring_up](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/995
- clause/ucie_995 · [no_answer](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/format6.json) · pass · evaluated under ucie/995
- clause/ucie_995 · [no_answer](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/995
- clause/ucie_995 · [no_answer](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/stream.json) · pass · evaluated under ucie/995
- clause/ucie_999 · [retrain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/999
- clause/ucie_999 · [retrain_and_losses](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999
- clause/ucie_999 · [retrain_any_time](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999
- clause/ucie_999_2 · [all_errors](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999_2
- clause/ucie_999_2 · [damage_long](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999_2
- clause/ucie_999_2 · [doubled_flits](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999_2
- clause/ucie_999_2 · [lost_flits](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999_2
- clause/ucie_999_2 · [lost_flits](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/999_2
- clause/ucie_999_2 · [repeat_lost](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999_2
- clause/ucie_999_3 · [power_states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999_3

**KV260** · K26-RETRY · [Component · physical log](../../runs/2026-12-29-retry/fpga/board.log) · Exercised the Format 6 header builder and CRC function in isolation. Still open · Exercise negotiation, flow control, traffic recovery and a real peer. · [Timing](../../runs/2026-12-29-retry/fpga/timing.rpt)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · clock tree · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

Design mapping

- `rtl/ucie/ucie_adapter_tx.sv` → ucie_adapter_wrap (enclosing)
