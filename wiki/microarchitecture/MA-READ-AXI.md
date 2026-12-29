# AXI read ingress

[All plans](index.md) · [MA-READ-AXI in the dashboard](../../index.html#ma/MA-READ-AXI) · Draft · Revision `e45496cec345`

## Micro Architecture Planning

**Interface** · Read address and return channels

Validate aligned 64 B to 4 KiB bursts within one page. Queue legal work by ID, port and plane.

**Control, limits and open checks** · Compare timer and batch release. Hold return ready low and check order and scratchpad bounds.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_read.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-batch

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-READ](../trace/SS-READ.md) → [IP-hbf-batch](../trace/IP-hbf-batch.md) → **MA-READ-AXI** · primary · SS-READ-AXI

[need/batch · Let a batch request release waiting reads](../sdd/HBF.md#ip-hbf-batch)

A batch hint should release pending reads across ports and planes without waiting for the timer. Without a hint, honor the configured delay.

**RTL Implementation** · partial · [rtl/hbf/hbf_rd_sense.sv L159](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_sense.sv#L159) · [rtl/hbf/hbf_rd_sense.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_sense.sv#L160)

**Verification** · [V-hbf-batch](../trace/V-hbf-batch.md) · gap · 4/7 criteria passed · 12 evidence records · [Revalidation · required](../../sdd.html#need/batch)

- clause/batch_1383 · [test/tb/hbf/test_hbf_read.py::batch](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/batch
- clause/batch_2199 · [test/tb/hbf/test_hbf_read.py::long_list](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/batch
- clause/batch_2199 · [test/tb/hbf/test_hbf_read.py::pages](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/batch
- clause/batch_2199 · [test/tb/hbf/test_hbf_read.py::single_reads_outstanding](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/batch
- clause/batch_2234 · [test/tb/hbf/test_hbf_read.py::batch](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/batch
- clause/batch_2241 · [test/tb/hbf/test_hbf_read.py::batch](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/batch

**PnR** · Physical scope for this IP

- [PNR-hbf_rd_core](../trace/PNR-hbf_rd_core.md) · clock tree · [Historical clock tree · hbf_rd_core_asap7_1000_cg_c3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L40) · Check timing again for the read directory.

Design mapping

- `rtl/hbf/hbf_rd_sense.sv` → hbf_rd_core (enclosing)

### IP-hbf-read_order

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-READ](../trace/SS-READ.md) → [IP-hbf-read_order](../trace/IP-hbf-read_order.md) → **MA-READ-AXI** · primary · SS-READ-AXI

[need/read_order · Return reads in order for each ID](../sdd/HBF.md#ip-hbf-read_order)

Keep the original order for requests that share an ID. Independent IDs may finish in a different order.

Other plans · [MA-ID](MA-ID.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_rd_port.sv L172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L172) · [rtl/hbf/hbf_rd_port.sv L218](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L218)

**Verification** · [V-hbf-read_order](../trace/V-hbf-read_order.md) · gap · 9/10 criteria passed · 24 evidence records · [Revalidation · required](../../sdd.html#need/read_order)

- clause/read_order_1461 · [test/tb/hbf_csr/test_route.py::slow_flash_and_equal_ids](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/read_order
- clause/read_order_2214 · [test/tb/hbf/test_hbf_read.py::cache_rules](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_order
- clause/read_order_2214 · [test/tb/hbf/test_hbf_read.py::independent](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_order
- clause/read_order_2214_2 · [test/tb/hbf/test_hbf_read.py::id_comes_back](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_order
- clause/read_order_2214_2 · [test/tb/hbf/test_hbf_read.py::same_id](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_order
- clause/read_order_2217 · [test/tb/hbf/test_hbf_read.py::cache_rules](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_order
- clause/read_order_2219 · [test/tb/hbf/test_hbf_read.py::turns](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_order
- clause/read_order_2219_2 · [test/tb/hbf/test_hbf_read.py::cache_rules](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_order
- clause/read_order_2219_2 · [test/tb/hbf/test_hbf_read.py::turns](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_order
- clause/read_order_2221 · [test/tb/hbf/test_hbf_read.py::cache_rules](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_order
- clause/read_order_2224 · [test/tb/hbf/test_hbf_read.py::cache_rules](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_order
- clause/read_order_612 · [test/tb/hbf/test_hbf_read.py::independent](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_order
- clause/read_order_612 · [test/tb/hbf_csr/test_route.py::nobody_takes_the_answers](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/read_order

**PnR** · Physical scope for this IP

- [PNR-hbf_rd_port](../trace/PNR-hbf_rd_port.md) · accepted · [Historical accepted · hbf_rd_port_asap7_900_PL_LG7XD3_cg_hard_p3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L54)

Design mapping

- `rtl/hbf/hbf_rd_core.sv` → hbf_rd_core (block)
- `rtl/hbf/hbf_rd_port.sv` → hbf_rd_port (block)

### IP-hbf-read_sizes

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-READ](../trace/SS-READ.md) → [IP-hbf-read_sizes](../trace/IP-hbf-read_sizes.md) → **MA-READ-AXI** · primary · SS-READ-AXI

[need/read_sizes · Keep each read inside one page](../sdd/HBF.md#ip-hbf-read_sizes)

Accept aligned reads from 64 bytes to 4 KiB in 64-byte steps. Reject a burst that crosses a 4 KiB page boundary.

**RTL Implementation** · full · [rtl/hbf/hbf_rd_port.sv L162](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L162) · [rtl/hbf/hbf_rd_port.sv L169](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L169) · [rtl/hbf/hbf_rd_port.sv L366](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L366)

**Verification** · [V-hbf-read_sizes](../trace/V-hbf-read_sizes.md) · pass · 9/9 criteria passed · 34 evidence records · [Revalidation · required](../../sdd.html#need/read_sizes)

- clause/read_sizes_2199 · [test/tb/hbf/test_hbf_read.py::pages](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_2199 · [test/tb/hbf/test_hbf_read.py::single_reads_outstanding](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_2199_2 · [test/tb/hbf/test_hbf_read.py::single_reads_outstanding](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_2201 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_2202 · [test/tb/hbf/test_hbf_read.py::mixed_fast](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_2202 · [test/tb/hbf/test_hbf_read.py::same_id](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_2205 · [test/tb/hbf/test_hbf_read.py::high_ids](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_2205 · [test/tb/hbf/test_hbf_read.py::id_table](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_2205 · [test/tb/hbf/test_hbf_read.py::same_id](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_2205 · [test/tb/hbf/test_hbf_read.py::single_reads_outstanding](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_547 · [test/tb/hbf/test_hbf_read.py::mixed](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_547 · [test/tb/hbf/test_hbf_read.py::mixed_fast](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_547_2 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_548 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_616 · [test/tb/hbf/test_hbf_read.py::crowd](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_616 · [test/tb/hbf/test_hbf_read.py::page_over_all_ports](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes
- clause/read_sizes_616 · [test/tb/hbf/test_hbf_read.py::shared](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_sizes

**PnR** · Physical scope for this IP

- [PNR-hbf_rd_port](../trace/PNR-hbf_rd_port.md) · accepted · [Historical accepted · hbf_rd_port_asap7_900_PL_LG7XD3_cg_hard_p3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L54)

Design mapping

- `rtl/hbf/hbf_rd_port.sv` → hbf_rd_port (block)

### IP-hbf-scratchpad

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-IO](../trace/SS-IO.md) → [IP-hbf-scratchpad](../trace/IP-hbf-scratchpad.md) → **MA-READ-AXI** · primary · SS-READ-AXI

[need/scratchpad · Expose only the scratchpad capacity that exists](../sdd/HBF.md#ip-hbf-scratchpad)

If enabled, check capacity, priority and reset behavior. If omitted, report zero capacity and reject access as specified.

**RTL Implementation** · deferred · No reviewed RTL location

**Verification** · [V-hbf-scratchpad](../trace/V-hbf-scratchpad.md) · deferred · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#need/scratchpad)

**PnR** · Physical scope for this IP

- [PNR-optional](../trace/PNR-optional.md) · separate

### IP-hbf-types

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-hbf-types](../trace/IP-hbf-types.md) → **MA-READ-AXI** · shared · SS-READ-AXI

[need/types · Send each command to the right destination](../sdd/HBF.md#ip-hbf-types)

Use AxUSER to distinguish flash, scratchpad and management requests. Return the correct type and report unsupported values.

Other plans · [MA-CHANNEL](MA-CHANNEL.md) · [MA-ADMIN](MA-ADMIN.md) · [MA-LINK-DATA](MA-LINK-DATA.md) · [MA-WR-COLLECT](MA-WR-COLLECT.md)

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
