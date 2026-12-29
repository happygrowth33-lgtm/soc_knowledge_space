# Automatic erase scheduling

[All plans](index.md) · [MA-ER-AUTO in the dashboard](../../index.html#ma/MA-ER-AUTO) · Draft · Revision `239e38ead910`

## Micro Architecture Planning

**Interface** · Program scheduler and block metadata

Reserve the target block through erase busy and completion. Gate the first program on erase success.

**Control, limits and open checks** · Interrupt each transition and recover a consistent block state at boot. Confirm program and erase intervals.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/planes.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-nand-N04

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N04](../trace/IP-nand-N04.md) → **MA-ER-AUTO** · shared · SS-ER-AUTO

[nand/N04 · Make progress on writes and erases](../sdd/NAND.md#ip-nand-n04)

A continuous stream of reads must still leave opportunities to program and erase blocks.

Other plans · [MA-COMMAND](MA-COMMAND.md)

**RTL Implementation** · full · [rtl/hbf/hbf_cmd.sv L26](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L26) · [rtl/hbf/hbf_cmd.sv L185](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L185) · [rtl/hbf/hbf_cmd.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L196)

**Verification** · [V-nand-N04](../trace/V-nand-N04.md) · pass · 2/2 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N04)

- all.never_shut_out · [never_shut_out](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N04
- all.reads_first · [reads_first](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N04

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

Design mapping

- `rtl/hbf/hbf_cmd.sv` → hbf_cmd (block)

### IP-nand-N21

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N21](../trace/IP-nand-N21.md) → **MA-ER-AUTO** · primary · SS-ER-AUTO

[nand/N21 · Honor program and erase timing](../sdd/NAND.md#ip-nand-n21)

Check the busy interval, completion time and error status for each operation.

Other plans · [MA-WR-PROG](MA-WR-PROG.md)

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-nand-N21](../trace/V-nand-N21.md) · gap · 0/3 criteria passed · 3 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N21)

- misuse.misuse_0 · [misuse_0](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N21
- misuse.misuse_1 · [misuse_1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N21
- nand.program_and_erase · [program_and_erase](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N21

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

### IP-nand-N22

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N22](../trace/IP-nand-N22.md) → **MA-ER-AUTO** · shared · SS-ER-AUTO

[nand/N22 · Reject invalid page writes](../sdd/NAND.md#ip-nand-n22)

Detect writes to an unerased page, an out-of-order page or an incomplete page.

Other plans · [MA-WR-PROG](MA-WR-PROG.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_blk_eng.sv L415](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L415)

**Verification** · [V-nand-N22](../trace/V-nand-N22.md) · gap · 0/3 criteria passed · 3 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N22)

- misuse.misuse_2 · [misuse_2](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N22
- misuse.misuse_3 · [misuse_3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N22
- misuse.misuse_4 · [misuse_4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N22

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)

### IP-nand-N23

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N23](../trace/IP-nand-N23.md) → **MA-ER-AUTO** · shared · SS-ER-AUTO

[nand/N23 · Keep factory-marked bad blocks out of service](../sdd/NAND.md#ip-nand-n23)

Mark a block as defective before startup and check that normal requests never select it.

Other plans · [MA-BLOCK](MA-BLOCK.md)

**RTL Implementation** · full · [rtl/hbf/hbf_blk_eng.sv L153](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L153) · [rtl/hbf/hbf_boot.sv L747](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L747)

**Verification** · [V-nand-N23](../trace/V-nand-N23.md) · pass · 2/2 criteria passed · 2 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N23)

- boot.first_start · [first_start](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N23
- clause/bad_blocks_560_2 · [test/tb/hbf_blk/test_hbf_blk.py::jobs](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)
- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-nand-N24

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N24](../trace/IP-nand-N24.md) → **MA-ER-AUTO** · primary · SS-ER-AUTO

[nand/N24 · Recover after power fails during a write or erase](../sdd/NAND.md#ip-nand-n24)

Cut power at several points in the operation. On restart, reject incomplete data and preserve unrelated blocks.

Other plans · [MA-TABLE](MA-TABLE.md) · [MA-WR-PROG](MA-WR-PROG.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448)

**Verification** · [V-nand-N24](../trace/V-nand-N24.md) · gap · 0/3 criteria passed · 3 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N24)

- full.power_cut · [power_cut](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N24
- wrong69.misuse_3 · [misuse_3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N24
- wrong69.misuse_4 · [misuse_4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N24

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-hbf-write_order

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-WRITE](../trace/SS-WRITE.md) → [IP-hbf-write_order](../trace/IP-hbf-write_order.md) → **MA-ER-AUTO** · shared · SS-ER-AUTO

[need/write_order · Write the pages of a block in sequence](../sdd/HBF.md#ip-hbf-write_order)

Start at page zero. Report 0x2 for a page already written and 0x6 for a skipped page, with the correct detail code.

Other plans · [MA-WR-PROG](MA-WR-PROG.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_blk_eng.sv L415](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L415) · [rtl/hbf/hbf_blk_eng.sv L1238](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1238) · [rtl/hbf/hbf_wr_pln.sv L234](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L234)

**Verification** · [V-hbf-write_order](../trace/V-hbf-write_order.md) · gap · 10/11 criteria passed · 12 evidence records · [Revalidation · unchanged](../../sdd.html#need/write_order)

- clause/write_order_2274 · [test/tb/hbf_wr/test_hbf_wr.py::rounds](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_order
- clause/write_order_2285 · [test/tb/hbf_wr/test_hbf_wr.py::chain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_order
- clause/write_order_2285_2 · [test/tb/hbf_wr/test_hbf_wr.py::chain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_order
- clause/write_order_2285_2 · [test/tb/hbf_wr/test_hbf_wr.py::last_page](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_order
- clause/write_order_2442 · [test/tb/hbf_wr/test_hbf_wr.py::twice](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_order
- clause/write_order_2445 · [test/tb/hbf_wr/test_hbf_wr.py::twice](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_order
- clause/write_order_2477 · [test/tb/hbf_blk/test_hbf_blk.py::first_steps](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/write_order
- clause/write_order_5145 · [test/tb/hbf_wr/test_hbf_wr.py::twice](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_order
- clause/write_order_5177 · [test/tb/hbf_wr/test_hbf_wr.py::at_once](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_order
- clause/write_order_5177 · [test/tb/hbf_wr/test_hbf_wr.py::storm_plain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_order
- clause/write_order_5178 · [test/tb/hbf_wr/test_hbf_wr.py::chain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_order
- clause/write_order_5181 · [test/tb/hbf_wr/test_hbf_wr.py::skipped](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/write_order

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)
- `rtl/hbf/hbf_wr_pln.sv` → hbf_dat (enclosing)
