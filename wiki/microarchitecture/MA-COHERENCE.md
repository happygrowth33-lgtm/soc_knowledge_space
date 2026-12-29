# Read-after-write ordering

[All plans](index.md) · [MA-COHERENCE in the dashboard](../../index.html#ma/MA-COHERENCE) · Draft · Revision `7f7a88b9cd3c`

## Micro Architecture Planning

**Interface** · HBF route and memory mesh

Track outstanding writes by address. Delay or forward a conflicting read until the newest data can be returned.

**Control, limits and open checks** · Compare write visibility under stalled responses and different route delays.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/soc.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-raw

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-READ](../trace/SS-READ.md) → [IP-hbf-raw](../trace/IP-hbf-raw.md) → **MA-COHERENCE** · primary · SS-COHERENCE

[need/raw · Read the latest write to an address](../sdd/HBF.md#ip-hbf-raw)

Return the new data or report a pending write with 0xA. Never return an older copy as a successful read.

**RTL Implementation** · partial · [rtl/hbf/hbf_rd_plane.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L118) · [rtl/hbf/hbf_route.sv L386](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_route.sv#L386) · [rtl/hbf/hbf_wr_core.sv L175](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_core.sv#L175)

**Verification** · [V-hbf-raw](../trace/V-hbf-raw.md) · gap · 5/8 criteria passed · 12 evidence records · [Revalidation · required](../../sdd.html#need/raw)

- clause/raw_2305 · [test/tb/hbf_csr/test_cmd.py::read_behind_a_write_behind_an_exchange](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/raw
- clause/raw_2305 · [test/tb/hbf_csr/test_route.py::read_after_write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/raw
- clause/raw_2305 · [test/tb/hbf_csr/test_route.py::read_behind_a_queue_of_writes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/raw
- clause/raw_2305 · [test/tb/hbf_csr/test_route.py::read_beside_a_write](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/raw
- clause/raw_2305_3 · [test/tb/hbf/test_hbf_read.py::forgotten_copies](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/raw
- clause/raw_2305_3 · [test/tb/hbf/test_hbf_read.py::writer](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/raw
- clause/raw_2307 · [test/tb/hbf/test_hbf_read.py::unfinished_writes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/raw
- clause/raw_2309 · [test/tb/hbf_csr/test_route.py::read_does_not_wait_for_ever](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/raw
- clause/raw_2309_2 · [test/tb/hbf_wr/test_hbf_wr.py::warm_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/raw

**PnR** · Physical scope for this IP

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

- [PNR-hbf_rd_dir](../trace/PNR-hbf_rd_dir.md) · accepted · [Historical accepted · hbf_rd_dir_asap7_900_PL_LG7NP_Q0LAT_Q0_cg_hard_p3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L55) · The read plane now handles retries and read ownership differently. · FF Setup open (cloud_local_both_ff) / SS Setup open (cloud_local_both_ss)

- [PNR-hbf_route](../trace/PNR-hbf_route.md) · accepted · [Historical accepted · hbf_route_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L39)

- [PNR-hbf_wr_ctl](../trace/PNR-hbf_wr_ctl.md) · accepted · [Historical accepted · hbf_wr_ctl_asap7_1000_cg_v2_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L41) · Check the write directory connections and timing.

Design mapping

- `rtl/hbf/hbf_rd_plane.sv` → hbf_rd_core (enclosing)
- `rtl/hbf/hbf_route.sv` → hbf_route (block)

### IP-hbf-write_answer

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-WRITE](../trace/SS-WRITE.md) → [IP-hbf-write_answer](../trace/IP-hbf-write_answer.md) → **MA-COHERENCE** · shared · SS-COHERENCE

[need/write_answer · Acknowledge a write only when it finishes](../sdd/HBF.md#ip-hbf-write_answer)

Send one AXI write response after the data is stored or a final error is known. Check stalls and repeated IDs.

Other plans · [MA-WR-RESP](MA-WR-RESP.md)

**RTL Implementation** · full · [rtl/hbf/hbf_wr_ans.sv L384](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_ans.sv#L384) · [rtl/hbf/hbf_wr_ans.sv L390](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_ans.sv#L390) · [rtl/hbf/hbf_wr_pln.sv L272](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L272)

**Verification** · [V-hbf-write_answer](../trace/V-hbf-write_answer.md) · gap · 6/10 criteria passed · 8 evidence records · [Revalidation · unchanged](../../sdd.html#need/write_answer)

- clause/write_answer_1461 · [test/tb/hbf_wr/test_hbf_wr.py::one_id](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_answer
- clause/write_answer_1461 · [test/tb/hbf_wr/test_hbf_wr.py::same_id](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_answer
- clause/write_answer_2269 · [test/tb/hbf_wr/test_hbf_wr.py::program_fails](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_answer
- clause/write_answer_2437 · [test/tb/hbf_wr/test_hbf_wr.py::fields](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_answer
- clause/write_answer_2447 · [test/tb/hbf_wr/test_hbf_wr.py::fields](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_answer
- clause/write_answer_2447 · [test/tb/hbf_wr/test_hbf_wr.py::one_id](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_answer
- clause/write_answer_2537 · [test/tb/hbf_csr/test_route.py::severe](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/write_answer
- clause/write_answer_612 · [test/tb/hbf_csr/test_route.py::nobody_takes_the_answers](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/write_answer

**PnR** · Physical scope for this IP

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

- [PNR-hbf_wr_ctl](../trace/PNR-hbf_wr_ctl.md) · accepted · [Historical accepted · hbf_wr_ctl_asap7_1000_cg_v2_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L41) · Check the write directory connections and timing.

Design mapping

- `rtl/hbf/hbf_wr_ans.sv` → hbf_wr_ctl (enclosing)
- `rtl/hbf/hbf_wr_pln.sv` → hbf_dat (enclosing)

### IP-npu-R23

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R23](../trace/IP-npu-R23.md) → **MA-COHERENCE** · primary · SS-COHERENCE

[npu/R23 · Return the same result regardless of timing](../sdd/NPU.md#ip-npu-r23)

Read back the latest committed write and compare results while changing delays, phase and stalls independently.

**RTL Implementation** · partial · [rtl/soc/mem_end.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L97) · [rtl/soc/mem_node.sv L149](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_node.sv#L149)

**Verification** · [V-npu-R23](../trace/V-npu-R23.md) · gap · 0/4 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R23)

**PnR** · Physical scope for this IP

- [PNR-software](../trace/PNR-software.md) · separate

- [PNR-system](../trace/PNR-system.md) · separate
