# Write fragment collection

[All plans](index.md) · [MA-WR-COLLECT in the dashboard](../../index.html#ma/MA-WR-COLLECT) · Draft · Revision `c94812efbbe3`

## Micro Architecture Planning

**Interface** · Write ingress and pending-page directory

Validate 64 B to 4 KiB fragments, track coverage per page and issue exactly one program when complete.

**Control, limits and open checks** · Return 0x4 on slot exhaustion and 0x5 on partial-page timeout. Check slot release and following pages.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_channel.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-collect

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-WRITE](../trace/SS-WRITE.md) → [IP-hbf-collect](../trace/IP-hbf-collect.md) → **MA-WR-COLLECT** · primary · SS-WR-COLLECT

[need/collect · Handle an incomplete page write](../sdd/HBF.md#ip-hbf-collect)

Program a complete page once. If the timer expires before the last fragment arrives, return 0x5 and handle later pages in the right order.

**RTL Implementation** · full · [rtl/hbf/hbf_wr_dir.sv L180](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_dir.sv#L180) · [rtl/hbf/hbf_wr_dir.sv L190](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_dir.sv#L190)

**Verification** · [V-hbf-collect](../trace/V-hbf-collect.md) · pass · 8/8 criteria passed · 11 evidence records · [Revalidation · unchanged](../../sdd.html#need/collect)

- clause/collect_2270 · [test/tb/hbf_wr/test_hbf_wr.py::limit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/collect
- clause/collect_2270 · [test/tb/hbf_wr/test_hbf_wr.py::storm_plain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/collect
- clause/collect_2276 · [test/tb/hbf_wr/test_hbf_wr.py::late](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/collect
- clause/collect_2276 · [test/tb/hbf_wr/test_hbf_wr.py::storm_settings](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/collect
- clause/collect_2276_2 · [test/tb/hbf_wr/test_hbf_wr.py::late_long](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/collect
- clause/collect_2277 · [test/tb/hbf_wr/test_hbf_wr.py::late](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/collect
- clause/collect_2277_2 · [test/tb/hbf_csr/test_regs.py::settings_reach_their_places](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/collect
- clause/collect_2278 · [test/tb/hbf_wr/test_hbf_wr.py::late](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/collect
- clause/collect_2278 · [test/tb/hbf_wr/test_hbf_wr.py::storm_settings](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/collect
- clause/collect_2477 · [test/tb/hbf_wr/test_hbf_wr.py::late](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/collect
- clause/collect_5174 · [test/tb/hbf_wr/test_hbf_wr.py::storm_settings](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/collect

**PnR** · Physical scope for this IP

- [PNR-hbf_wr_ctl](../trace/PNR-hbf_wr_ctl.md) · accepted · [Historical accepted · hbf_wr_ctl_asap7_1000_cg_v2_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L41) · Check the write directory connections and timing.

- [PNR-hbf_wr_dir](../trace/PNR-hbf_wr_dir.md) · accepted · [Historical accepted · hbf_wr_dir_asap7_900_cg_hard_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L57) · The signal that confirms a mapping update has changed.

Design mapping

- `rtl/hbf/hbf_wr_dir.sv` → hbf_wr_dir (block)

### IP-hbf-pending

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-WRITE](../trace/SS-WRITE.md) → [IP-hbf-pending](../trace/IP-hbf-pending.md) → **MA-WR-COLLECT** · primary · SS-WR-COLLECT

[need/pending · Limit the number of unfinished writes](../sdd/HBF.md#ip-hbf-pending)

Fill the available slots, reject the next page with 0x4 and check that a completed page releases one slot.

**RTL Implementation** · full · [rtl/hbf/hbf_csr_regs.sv L231](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L231) · [rtl/hbf/hbf_wr_dir.sv L649](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_dir.sv#L649)

**Verification** · [V-hbf-pending](../trace/V-hbf-pending.md) · gap · 6/7 criteria passed · 9 evidence records · [Revalidation · unchanged](../../sdd.html#need/pending)

- clause/pending_2280 · [test/tb/hbf_wr/test_hbf_wr.py::limit_small](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/pending
- clause/pending_2280 · [test/tb/hbf_wr/test_hbf_wr.py::storm_settings](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/pending
- clause/pending_2452 · [test/tb/hbf_wr/test_hbf_wr.py::limit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/pending
- clause/pending_2954 · [test/tb/hbf_wr/test_hbf_wr.py::many_commands](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/pending
- clause/pending_5158 · [test/tb/hbf_csr/test_regs.py::after_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/pending
- clause/pending_5158 · [test/tb/hbf_csr/test_regs.py::every_bit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/pending
- clause/pending_5164 · [test/tb/hbf_wr/test_hbf_wr.py::limit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/pending
- clause/pending_5167 · [test/tb/hbf_wr/test_hbf_wr.py::limit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/pending
- clause/pending_5167 · [test/tb/hbf_wr/test_hbf_wr.py::limit_edge](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/pending

**PnR** · Physical scope for this IP

- [PNR-hbf_wr_ctl](../trace/PNR-hbf_wr_ctl.md) · accepted · [Historical accepted · hbf_wr_ctl_asap7_1000_cg_v2_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L41) · Check the write directory connections and timing.

- [PNR-hbf_wr_dir](../trace/PNR-hbf_wr_dir.md) · accepted · [Historical accepted · hbf_wr_dir_asap7_900_cg_hard_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L57) · The signal that confirms a mapping update has changed.

Design mapping

- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)
- `rtl/hbf/hbf_wr_dir.sv` → hbf_wr_dir (block)

### IP-hbf-types

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-hbf-types](../trace/IP-hbf-types.md) → **MA-WR-COLLECT** · shared · SS-WR-COLLECT

[need/types · Send each command to the right destination](../sdd/HBF.md#ip-hbf-types)

Use AxUSER to distinguish flash, scratchpad and management requests. Return the correct type and report unsupported values.

Other plans · [MA-CHANNEL](MA-CHANNEL.md) · [MA-ADMIN](MA-ADMIN.md) · [MA-LINK-DATA](MA-LINK-DATA.md) · [MA-READ-AXI](MA-READ-AXI.md)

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

### IP-hbf-write_sizes

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-WRITE](../trace/SS-WRITE.md) → [IP-hbf-write_sizes](../trace/IP-hbf-write_sizes.md) → **MA-WR-COLLECT** · primary · SS-WR-COLLECT

[need/write_sizes · Build a full page from smaller writes](../sdd/HBF.md#ip-hbf-write_sizes)

Assemble aligned 64-byte to 4 KiB fragments into a single page. Reject bad addresses, lengths and end markers without saving any of the rejected data.

**RTL Implementation** · partial · [rtl/hbf/hbf_wr_dir.sv L190](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_dir.sv#L190) · [rtl/hbf/hbf_wr_in.sv L105](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_in.sv#L105)

**Verification** · [V-hbf-write_sizes](../trace/V-hbf-write_sizes.md) · gap · 6/9 criteria passed · 8 evidence records · [Revalidation · unchanged](../../sdd.html#need/write_sizes)

- clause/write_sizes_2270 · [test/tb/hbf_wr/test_hbf_wr.py::singles](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_sizes
- clause/write_sizes_2270_3 · [test/tb/hbf_wr/test_hbf_wr.py::singles](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_sizes
- clause/write_sizes_2447 · [test/tb/hbf_wr/test_hbf_wr.py::fields](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_sizes
- clause/write_sizes_546 · [test/tb/hbf_wr/test_hbf_wr.py::fields](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_sizes
- clause/write_sizes_546_2 · [test/tb/hbf_wr/test_hbf_wr.py::one_page](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_sizes
- clause/write_sizes_612 · [test/tb/hbf_wr/test_hbf_wr.py::all_planes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_sizes
- clause/write_sizes_612 · [test/tb/hbf_wr/test_hbf_wr.py::singles](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_sizes
- clause/write_sizes_612 · [test/tb/hbf_wr/test_hbf_wr.py::storm_plain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_sizes

**PnR** · Physical scope for this IP

- [PNR-hbf_wr_ctl](../trace/PNR-hbf_wr_ctl.md) · accepted · [Historical accepted · hbf_wr_ctl_asap7_1000_cg_v2_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L41) · Check the write directory connections and timing.

- [PNR-hbf_wr_dir](../trace/PNR-hbf_wr_dir.md) · accepted · [Historical accepted · hbf_wr_dir_asap7_900_cg_hard_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L57) · The signal that confirms a mapping update has changed.

Design mapping

- `rtl/hbf/hbf_wr_dir.sv` → hbf_wr_dir (block)
- `rtl/hbf/hbf_wr_in.sv` → hbf_wr_ctl (enclosing)
