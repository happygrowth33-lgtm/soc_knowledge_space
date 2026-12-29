# Write completion and recovery

[All plans](index.md) · [MA-WR-RESP in the dashboard](../../index.html#ma/MA-WR-RESP) · Draft · Revision `8d6b19aed87b`

## Micro Architecture Planning

**Interface** · Program status, replacement and AXI response

Keep the write pending until program status is known. On failure, coordinate replacement before the final response.

**Control, limits and open checks** · Inject failure on the final spare. Verify response identity and that acknowledged data survives readback.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_channel.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-nand-N34

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N34](../trace/IP-nand-N34.md) → **MA-WR-RESP** · primary · SS-WR-RESP

[nand/N34 · Limit the impact of a failed program operation](../sdd/NAND.md#ip-nand-n34)

Identify every page affected by a failed program. Check that unrelated data stays readable.

**RTL Implementation** · full · [rtl/hbf/hbf_wr_ans.sv L384](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_ans.sv#L384) · [rtl/hbf/hbf_wr_pln.sv L150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L150)

**Verification** · [V-nand-N34](../trace/V-nand-N34.md) · pass · 4/4 criteria passed · 4 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N34)

- clause/program_fail_2498 · [test/tb/hbf_wr/test_hbf_wr.py::program_fails](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/program_fail
- clause/program_fail_2502 · [test/tb/hbf_blk/test_hbf_blk.py::first_steps](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/program_fail
- clause/program_fail_5177 · [test/tb/hbf_wr/test_hbf_wr.py::erase_fails](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/program_fail
- clause/program_fail_5202 · [test/tb/hbf_blk/test_hbf_blk.py::bad_blocks_with_data](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/program_fail

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

Design mapping

- `rtl/hbf/hbf_wr_ans.sv` → hbf_wr_ctl (enclosing)
- `rtl/hbf/hbf_wr_pln.sv` → hbf_dat (enclosing)

### IP-nand-N35

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N35](../trace/IP-nand-N35.md) → **MA-WR-RESP** · primary · SS-WR-RESP

[nand/N35 · Replace a failed block and handle the last spare](../sdd/NAND.md#ip-nand-n35)

Check each reassignment and verify the capacity report when the device runs out of replacements.

Other plans · [MA-BLOCK](MA-BLOCK.md)

**RTL Implementation** · full · [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172) · [rtl/hbf/hbf_blk_eng.sv L1223](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1223)

**Verification** · [V-nand-N35](../trace/V-nand-N35.md) · pass · 4/4 criteria passed · 4 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N35)

- clause/program_fail_2509 · [test/tb/hbf_wr/test_hbf_wr.py::program_fails](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/program_fail
- clause/program_fail_2519 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/program_fail
- clause/program_fail_2529 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/program_fail
- clause/program_fail_2531 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/program_fail

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)

### IP-nand-N36

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N36](../trace/IP-nand-N36.md) → **MA-WR-RESP** · shared · SS-WR-RESP

[nand/N36 · Warn when only one spare block remains](../sdd/NAND.md#ip-nand-n36)

Drive the spare count through the threshold and check the host notification and recovery path.

Other plans · [MA-BLOCK](MA-BLOCK.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172) · [rtl/hbf/hbf_csr_regs.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L196)

**Verification** · [V-nand-N36](../trace/V-nand-N36.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N36)

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)
- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)

### IP-hbf-program_fail

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-WRITE](../trace/SS-WRITE.md) → [IP-hbf-program_fail](../trace/IP-hbf-program_fail.md) → **MA-WR-RESP** · primary · SS-WR-RESP

[need/program_fail · Recover from a failed page program](../sdd/HBF.md#ip-hbf-program_fail)

Report the failure, isolate the affected data and verify that unrelated pages remain readable.

**RTL Implementation** · full · [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172) · [rtl/hbf/hbf_wr_pln.sv L150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L150)

**Verification** · [V-hbf-program_fail](../trace/V-hbf-program_fail.md) · pass · 8/8 criteria passed · 8 evidence records · [Revalidation · unchanged](../../sdd.html#need/program_fail)

- clause/program_fail_2498 · [test/tb/hbf_wr/test_hbf_wr.py::program_fails](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/program_fail
- clause/program_fail_2502 · [test/tb/hbf_blk/test_hbf_blk.py::first_steps](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/program_fail
- clause/program_fail_2509 · [test/tb/hbf_wr/test_hbf_wr.py::program_fails](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/program_fail
- clause/program_fail_2519 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/program_fail
- clause/program_fail_2529 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/program_fail
- clause/program_fail_2531 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/program_fail
- clause/program_fail_5177 · [test/tb/hbf_wr/test_hbf_wr.py::erase_fails](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/program_fail
- clause/program_fail_5202 · [test/tb/hbf_blk/test_hbf_blk.py::bad_blocks_with_data](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/program_fail

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)
- `rtl/hbf/hbf_wr_pln.sv` → hbf_dat (enclosing)

### IP-hbf-write_answer

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-WRITE](../trace/SS-WRITE.md) → [IP-hbf-write_answer](../trace/IP-hbf-write_answer.md) → **MA-WR-RESP** · primary · SS-WR-RESP

[need/write_answer · Acknowledge a write only when it finishes](../sdd/HBF.md#ip-hbf-write_answer)

Send one AXI write response after the data is stored or a final error is known. Check stalls and repeated IDs.

Other plans · [MA-COHERENCE](MA-COHERENCE.md)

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
