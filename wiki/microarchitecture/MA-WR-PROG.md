# Page program ordering

[All plans](index.md) · [MA-WR-PROG in the dashboard](../../index.html#ma/MA-WR-PROG) · Draft · Revision `7b589a58d65d`

## Micro Architecture Planning

**Interface** · Write plane and NAND interface

Validate the page sequence within the block, apply scrambling and issue program only to an eligible plane.

**Control, limits and open checks** · Reverse the transformation on readback. Reject out-of-order pages and check program timing under contention.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/planes.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-nand-N02

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N02](../trace/IP-nand-N02.md) → **MA-WR-PROG** · shared · SS-WR-PROG

[nand/N02 · Hold the command steady while stalled](../sdd/NAND.md#ip-nand-n02)

Keep the command and its payload unchanged until the receiving side accepts it.

Other plans · [MA-COMMAND](MA-COMMAND.md) · [MA-TSV-DATA](MA-TSV-DATA.md)

**RTL Implementation** · full · [rtl/hbf/hbf_cmd.sv L182](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L182) · [rtl/hbf/hbf_cmd.sv L199](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L199)

**Verification** · [V-nand-N02](../trace/V-nand-N02.md) · pass · 2/2 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N02)

- all.held_back · [held_back](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N02
- all.traffic · [traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N02

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

Design mapping

- `rtl/hbf/hbf_cmd.sv` → hbf_cmd (block)

### IP-nand-N21

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N21](../trace/IP-nand-N21.md) → **MA-WR-PROG** · shared · SS-WR-PROG

[nand/N21 · Honor program and erase timing](../sdd/NAND.md#ip-nand-n21)

Check the busy interval, completion time and error status for each operation.

Other plans · [MA-ER-AUTO](MA-ER-AUTO.md)

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-nand-N21](../trace/V-nand-N21.md) · gap · 0/3 criteria passed · 3 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N21)

- misuse.misuse_0 · [misuse_0](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N21
- misuse.misuse_1 · [misuse_1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N21
- nand.program_and_erase · [program_and_erase](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N21

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

### IP-nand-N22

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N22](../trace/IP-nand-N22.md) → **MA-WR-PROG** · primary · SS-WR-PROG

[nand/N22 · Reject invalid page writes](../sdd/NAND.md#ip-nand-n22)

Detect writes to an unerased page, an out-of-order page or an incomplete page.

Other plans · [MA-ER-AUTO](MA-ER-AUTO.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_blk_eng.sv L415](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L415)

**Verification** · [V-nand-N22](../trace/V-nand-N22.md) · gap · 0/3 criteria passed · 3 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N22)

- misuse.misuse_2 · [misuse_2](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N22
- misuse.misuse_3 · [misuse_3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N22
- misuse.misuse_4 · [misuse_4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N22

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)

### IP-nand-N24

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N24](../trace/IP-nand-N24.md) → **MA-WR-PROG** · shared · SS-WR-PROG

[nand/N24 · Recover after power fails during a write or erase](../sdd/NAND.md#ip-nand-n24)

Cut power at several points in the operation. On restart, reject incomplete data and preserve unrelated blocks.

Other plans · [MA-ER-AUTO](MA-ER-AUTO.md) · [MA-TABLE](MA-TABLE.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448)

**Verification** · [V-nand-N24](../trace/V-nand-N24.md) · gap · 0/3 criteria passed · 3 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N24)

- full.power_cut · [power_cut](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N24
- wrong69.misuse_3 · [misuse_3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N24
- wrong69.misuse_4 · [misuse_4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N24

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-nand-N26

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N26](../trace/IP-nand-N26.md) → **MA-WR-PROG** · primary · SS-WR-PROG

[nand/N26 · Restore the original data after scrambling](../sdd/NAND.md#ip-nand-n26)

Check the order of scrambling and error correction on both write and read paths.

**RTL Implementation** · partial · [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21) · [rtl/hbf/hbf_scr.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_scr.sv#L1)

**Verification** · [V-nand-N26](../trace/V-nand-N26.md) · gap · 0/2 criteria passed · 2 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N26)

- nand.contents_and_code · [contents_and_code](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N26
- scr.scrambled · [scrambled](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N26

**PnR** · Physical scope for this IP

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

- [PNR-hbf_rd_core](../trace/PNR-hbf_rd_core.md) · clock tree · [Historical clock tree · hbf_rd_core_asap7_1000_cg_c3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L40) · Check timing again for the read directory.

Design mapping

- `rtl/hbf/hbf_ecc_dec.sv` → hbf_ecc_dec (block)

### IP-hbf-write_order

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-WRITE](../trace/SS-WRITE.md) → [IP-hbf-write_order](../trace/IP-hbf-write_order.md) → **MA-WR-PROG** · primary · SS-WR-PROG

[need/write_order · Write the pages of a block in sequence](../sdd/HBF.md#ip-hbf-write_order)

Start at page zero. Report 0x2 for a page already written and 0x6 for a skipped page, with the correct detail code.

Other plans · [MA-ER-AUTO](MA-ER-AUTO.md)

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

### IP-tsv-T01

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T01](../trace/IP-tsv-T01.md) → **MA-WR-PROG** · shared · SS-WR-PROG

[tsv/T01 · Preserve bit order through the stack](../sdd/TSV.md#ip-tsv-t01)

Send known patterns in both directions and compare every bit at the receiving die.

Other plans · [MA-TSV-DATA](MA-TSV-DATA.md) · [MA-CORE](MA-CORE.md) · [MA-READ-SENSE](MA-READ-SENSE.md)

**RTL Implementation** · full · [rtl/hbf/hbf_die_chain.sv L75](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L75) · [rtl/hbf/hbf_die_chain.sv L87](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L87) · [rtl/hbf/hbf_die_pins.sv L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L66) · [rtl/hbf/hbf_die_pins.sv L74](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L74)

**Verification** · [V-tsv-T01](../trace/V-tsv-T01.md) · pass · 1/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T01)

- vertical.walking · [walking](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under tsv/T01

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_die_pins](../trace/PNR-hbf_die_pins.md) · accepted · [Historical accepted · hbf_die_pins_asap7_1000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L66)

- [PNR-package](../trace/PNR-package.md) · separate

Design mapping

- `rtl/hbf/hbf_die_pins.sv` → hbf_die_pins (block)
