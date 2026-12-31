# UCIe flit data path

[All plans](index.md) · [MA-LINK-DATA in the dashboard](../../index.html#ma/MA-LINK-DATA) · Draft · Revision `4b0dee40adc9`

## Micro Architecture Planning

**Interface** · AXI ports and streaming adapter

Pack channel, ID and payload with header protection and CRCs. Track credits and replay order across width conversion.

**Control, limits and open checks** · Corrupt one flit, stall a channel and compare the delivered sequence and response IDs with the accepted stream.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/ucie_adapter.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-types

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-hbf-types](../trace/IP-hbf-types.md) → **MA-LINK-DATA** · shared · SS-LINK-DATA

[need/types · Send each command to the right destination](../sdd/HBF.md#ip-hbf-types)

Use AxUSER to distinguish flash, scratchpad and management requests. Return the correct type and report unsupported values.

Other plans · [MA-CHANNEL](MA-CHANNEL.md) · [MA-ADMIN](MA-ADMIN.md) · [MA-READ-AXI](MA-READ-AXI.md) · [MA-WR-COLLECT](MA-WR-COLLECT.md)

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

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-hbf-ucie](../trace/IP-hbf-ucie.md) → **MA-LINK-DATA** · primary · SS-LINK-DATA

[need/ucie · Keep AXI traffic intact across UCIe](../sdd/HBF.md#ip-hbf-ucie)

Both ends must agree on the HBF profile, handle backpressure and recover from link errors without losing, duplicating or misrouting data.

Other plans · [MA-CHANNEL](MA-CHANNEL.md)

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

### IP-ucie-1014

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-1014](../trace/IP-ucie-1014.md) → **MA-LINK-DATA** · primary · SS-LINK-DATA

[ucie/1014 · Protect the flit header and both CRCs](../sdd/UCIe.md#ip-ucie-1014)

Compare the header and each half of the flit against the reference encoding. Check the response to injected bit errors.

**RTL Implementation** · full · [rtl/ucie/ucie_adapter_rx.sv L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_rx.sv#L76) · [rtl/ucie/ucie_adapter_tx.sv L205](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_tx.sv#L205)

**Verification** · [V-ucie-1014](../trace/V-ucie-1014.md) · pass · 1/1 criteria passed · 3 evidence records · [Revalidation · required](../../sdd.html#ucie/1014)

- clause/ucie_1014 · [crc_strength](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/1014
- clause/ucie_1014 · [every_bit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/1014
- clause/ucie_1014 · [reference](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/1014

**KV260** · K26-EVTBND · [Scenario · physical log](../../runs/2026-12-31-evtbnd/fpga/board.log) · The hardware compared 2,075 RX outputs on every cycle of eight 64-cycle reference sequences. Still open · Inject each individual payload and header bit and check the standard CRC independently. · [Timing](../../runs/2026-12-31-evtbnd/fpga/timing.rpt)

**KV260** · K26-RETRY · [Component · physical log](../../runs/2026-12-29-retry/fpga/board.log) · Checked 765 header combinations and a 126-byte CRC input with 1,008 basis vectors, zeros and a ramp. Still open · Test both flit halves, injected errors, receiver rejection and retry. · [Timing](../../runs/2026-12-29-retry/fpga/timing.rpt)

**PnR** · Physical scope for this IP

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · clock tree · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

Design mapping

- `rtl/ucie/ucie_adapter_rx.sv` → ucie_adapter_wrap (enclosing)
- `rtl/ucie/ucie_adapter_tx.sv` → ucie_adapter_wrap (enclosing)

### IP-ucie-1314

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-1314](../trace/IP-ucie-1314.md) → **MA-LINK-DATA** · primary · SS-LINK-DATA

[ucie/1314 · Return AXI responses to the right requester](../sdd/UCIe.md#ip-ucie-1314)

Mix ports, IDs and traffic directions while stalling the receiver. Every response must return to the port that issued the request.

Other plans · [MA-ID](MA-ID.md)

**RTL Implementation** · full · [rtl/link/hbf_link_core.sv L157](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_core.sv#L157) · [rtl/link/hbf_link_rx.sv L187](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_rx.sv#L187) · [rtl/link/hbf_link_tx.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_tx.sv#L118)

**Verification** · [V-ucie-1314](../trace/V-ucie-1314.md) · pass · 1/1 criteria passed · 4 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/1314)

- clause/ucie_1314 · [equal_low_ids](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/1314
- clause/ucie_1314 · [page_in_single_writes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/1314
- clause/ucie_1314 · [retrain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/1314
- clause/ucie_1314 · [same_id_in_order](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/1314

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · clock tree · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

### IP-ucie-3357

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-3357](../trace/IP-ucie-3357.md) → **MA-LINK-DATA** · primary · SS-LINK-DATA

[ucie/3357 · Track flow control per channel](../sdd/UCIe.md#ip-ucie-3357)

Exhaust credits on one channel and ensure the others continue to make progress without overspending their own credits.

**RTL Implementation** · full · [rtl/link/hbf_link_give.sv L46](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_give.sv#L46) · [rtl/link/hbf_link_give.sv L64](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_give.sv#L64)

**Verification** · [V-ucie-3357](../trace/V-ucie-3357.md) · pass · 1/1 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/3357)

- clause/ucie_3357 · [blocked_channel/stuck=ar_pm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/3357
- clause/ucie_3357 · [blocked_channel/stuck=aw_pm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/3357
- clause/ucie_3357 · [blocked_channel/stuck=b_pm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/3357
- clause/ucie_3357 · [blocked_channel/stuck=r_pm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/3357
- clause/ucie_3357 · [blocked_channel/stuck=w_pm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/3357
- clause/ucie_3357 · [blocked_port](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/3357

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · clock tree · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

### IP-ucie-3360

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-ucie-3360](../trace/IP-ucie-3360.md) → **MA-LINK-DATA** · primary · SS-LINK-DATA

[ucie/3360 · Preserve data across host bus widths](../sdd/UCIe.md#ip-ucie-3360)

Convert traffic between supported widths and compare byte positions, masks, ordering and transaction boundaries.

**RTL Implementation** · absent · [rtl/link/hbf_link_dev.sv L42](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_dev.sv#L42) · [rtl/link/hbf_link_dev.sv L54](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_dev.sv#L54)

**Verification** · [V-ucie-3360](../trace/V-ucie-3360.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#ucie/3360)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-npu_link_host](../trace/PNR-npu_link_host.md) · clock tree · [Historical clock tree · npu_link_host_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L74)

### IP-ucie-999_2

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-999_2](../trace/IP-ucie-999_2.md) → **MA-LINK-DATA** · primary · SS-LINK-DATA

[ucie/999_2 · Replay damaged traffic in order](../sdd/UCIe.md#ip-ucie-999_2)

Drop, repeat and corrupt flits. Compare the delivered data with the original stream and flag every missing or duplicated transfer.

**RTL Implementation** · full · [rtl/ucie/ucie_adapter_rx.sv L182](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_rx.sv#L182) · [rtl/ucie/ucie_adapter_tx.sv L121](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_tx.sv#L121)

**Verification** · [V-ucie-999_2](../trace/V-ucie-999_2.md) · pass · 1/1 criteria passed · 6 evidence records · [Revalidation · required](../../sdd.html#ucie/999_2)

- clause/ucie_999_2 · [all_errors](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999_2
- clause/ucie_999_2 · [damage_long](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999_2
- clause/ucie_999_2 · [doubled_flits](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999_2
- clause/ucie_999_2 · [lost_flits](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999_2
- clause/ucie_999_2 · [lost_flits](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/999_2
- clause/ucie_999_2 · [repeat_lost](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json) · pass · evaluated under ucie/999_2

**KV260** · K26-EVTBND · [Component · physical log](../../runs/2026-12-31-evtbnd/fpga/board.log) · The event-window RTL reported 21 sequence errors and 156 accepted payloads. All eight deliberate comparison errors were detected. Still open · Prove ordering across repeated losses and ACK drops with a sender and a complete link. · [Timing](../../runs/2026-12-31-evtbnd/fpga/timing.rpt)

**PnR** · Physical scope for this IP

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · clock tree · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

Design mapping

- `rtl/ucie/ucie_adapter_rx.sv` → ucie_adapter_wrap (enclosing)
- `rtl/ucie/ucie_adapter_tx.sv` → ucie_adapter_wrap (enclosing)
