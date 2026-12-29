# Transaction identity

[All plans](index.md) · [MA-ID in the dashboard](../../index.html#ma/MA-ID) · Draft · Revision `ef97ee0d8515`

## Micro Architecture Planning

**Interface** · Group reads and control replies

Match each reply with its outstanding owner. Prevent reuse across a timeout or an unfinished step.

**Control, limits and open checks** · Hold a previous reply past the step boundary. Verify that it cannot satisfy the next request.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/soc.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-read_order

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-READ](../trace/SS-READ.md) → [IP-hbf-read_order](../trace/IP-hbf-read_order.md) → **MA-ID** · shared · SS-ID

[need/read_order · Return reads in order for each ID](../sdd/HBF.md#ip-hbf-read_order)

Keep the original order for requests that share an ID. Independent IDs may finish in a different order.

Other plans · [MA-READ-AXI](MA-READ-AXI.md)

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

### IP-sys-S32

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S32](../trace/IP-sys-S32.md) → **MA-ID** · primary · SS-ID

[sys/S32 · Keep late responses away from reused IDs](../sdd/SYS.md#ip-sys-s32)

Delay an old response until its ID is reused. The new transaction must never receive that response.

Other plans · [MA-ISSUE](MA-ISSUE.md)

**RTL Implementation** · partial · [rtl/soc/ctl_tile.sv L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ctl_tile.sv#L92) · [rtl/soc/mesh_router.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mesh_router.sv#L160)

**Verification** · [V-sys-S32](../trace/V-sys-S32.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S32)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate

### IP-sys-S33

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S33](../trace/IP-sys-S33.md) → **MA-ID** · primary · SS-ID

[sys/S33 · Reuse group numbers only after a step ends](../sdd/SYS.md#ip-sys-s33)

Hold a response across a step boundary and check that it cannot complete work for the next group.

**RTL Implementation** · partial · [rtl/soc/mem_node.sv L149](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_node.sv#L149)

**Verification** · [V-sys-S33](../trace/V-sys-S33.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S33)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate

### IP-ucie-1314

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-1314](../trace/IP-ucie-1314.md) → **MA-ID** · shared · SS-ID

[ucie/1314 · Return AXI responses to the right requester](../sdd/UCIe.md#ip-ucie-1314)

Mix ports, IDs and traffic directions while stalling the receiver. Every response must return to the port that issued the request.

Other plans · [MA-LINK-DATA](MA-LINK-DATA.md)

**RTL Implementation** · full · [rtl/link/hbf_link_core.sv L157](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L157) · [rtl/link/hbf_link_rx.sv L187](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_rx.sv#L187) · [rtl/link/hbf_link_tx.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_tx.sv#L118)

**Verification** · [V-ucie-1314](../trace/V-ucie-1314.md) · pass · 1/1 criteria passed · 4 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/1314)

- clause/ucie_1314 · [equal_low_ids](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/1314
- clause/ucie_1314 · [page_in_single_writes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/1314
- clause/ucie_1314 · [retrain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/1314
- clause/ucie_1314 · [same_id_in_order](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/1314

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · clock tree · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)
