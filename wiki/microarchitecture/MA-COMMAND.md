# NAND command arbiter

[All plans](index.md) · [MA-COMMAND in the dashboard](../../index.html#ma/MA-COMMAND) · Draft · Revision `26eba84407d3`

## Micro Architecture Planning

**Interface** · Boot and normal command ports

Select a free plane and hold opcode, address and owner until accepted. Associate the response with that reservation.

**Control, limits and open checks** · Test handoff from boot, starvation under reads, plane timeout and reset with a command in flight.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/planes.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-nand-N01

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N01](../trace/IP-nand-N01.md) → **MA-COMMAND** · primary · SS-COMMAND

[nand/N01 · Route commands to the correct core channel](../sdd/NAND.md#ip-nand-n01)

Use the low plane bit to select the channel. Preserve the row, read level and command fields.

Other plans · [MA-READ-SENSE](MA-READ-SENSE.md)

**RTL Implementation** · full · [rtl/hbf/hbf_cmd.sv L145](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L145) · [rtl/hbf/hbf_cmd.sv L162](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L162) · [rtl/hbf/hbf_cmd.sv L227](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L227)

**Verification** · [V-nand-N01](../trace/V-nand-N01.md) · pass · 2/2 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N01)

- all.every_cycle · [every_cycle](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N01
- all.traffic · [traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N01

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

Design mapping

- `rtl/hbf/hbf_cmd.sv` → hbf_cmd (block)

### IP-nand-N02

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N02](../trace/IP-nand-N02.md) → **MA-COMMAND** · primary · SS-COMMAND

[nand/N02 · Hold the command steady while stalled](../sdd/NAND.md#ip-nand-n02)

Keep the command and its payload unchanged until the receiving side accepts it.

Other plans · [MA-TSV-DATA](MA-TSV-DATA.md) · [MA-WR-PROG](MA-WR-PROG.md)

**RTL Implementation** · full · [rtl/hbf/hbf_cmd.sv L182](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L182) · [rtl/hbf/hbf_cmd.sv L199](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L199)

**Verification** · [V-nand-N02](../trace/V-nand-N02.md) · pass · 2/2 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N02)

- all.held_back · [held_back](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N02
- all.traffic · [traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N02

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

Design mapping

- `rtl/hbf/hbf_cmd.sv` → hbf_cmd (block)

### IP-nand-N03

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N03](../trace/IP-nand-N03.md) → **MA-COMMAND** · primary · SS-COMMAND

[nand/N03 · Issue commands at the promised rate](../sdd/NAND.md#ip-nand-n03)

Measure the gap between accepted commands when the target is ready throughout the run.

**RTL Implementation** · full · [rtl/hbf/hbf_cmd.sv L137](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L137) · [rtl/hbf/hbf_cmd.sv L185](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L185)

**Verification** · [V-nand-N03](../trace/V-nand-N03.md) · pass · 2/2 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N03)

- all.every_cycle · [every_cycle](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N03
- all.one_by_one · [one_by_one](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N03

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

Design mapping

- `rtl/hbf/hbf_cmd.sv` → hbf_cmd (block)

### IP-nand-N04

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N04](../trace/IP-nand-N04.md) → **MA-COMMAND** · primary · SS-COMMAND

[nand/N04 · Make progress on writes and erases](../sdd/NAND.md#ip-nand-n04)

A continuous stream of reads must still leave opportunities to program and erase blocks.

Other plans · [MA-ER-AUTO](MA-ER-AUTO.md)

**RTL Implementation** · full · [rtl/hbf/hbf_cmd.sv L26](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L26) · [rtl/hbf/hbf_cmd.sv L185](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L185) · [rtl/hbf/hbf_cmd.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L196)

**Verification** · [V-nand-N04](../trace/V-nand-N04.md) · pass · 2/2 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N04)

- all.never_shut_out · [never_shut_out](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N04
- all.reads_first · [reads_first](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N04

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

Design mapping

- `rtl/hbf/hbf_cmd.sv` → hbf_cmd (block)

### IP-nand-N05

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N05](../trace/IP-nand-N05.md) → **MA-COMMAND** · primary · SS-COMMAND

[nand/N05 · Prevent a second command from claiming a busy plane](../sdd/NAND.md#ip-nand-n05)

Cover the delay between issuing a command and seeing its busy flag. Only one owner may use the plane.

**RTL Implementation** · full · [rtl/hbf/hbf_cmd.sv L244](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L244) · [rtl/hbf/hbf_cmd.sv L254](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L254)

**Verification** · [V-nand-N05](../trace/V-nand-N05.md) · pass · 2/2 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N05)

- all.reset_of_the_core_dies · [reset_of_the_core_dies](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N05
- all.traffic · [traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N05

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

Design mapping

- `rtl/hbf/hbf_cmd.sv` → hbf_cmd (block)

### IP-nand-N06

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N06](../trace/IP-nand-N06.md) → **MA-COMMAND** · primary · SS-COMMAND

[nand/N06 · Return each sensing result once](../sdd/NAND.md#ip-nand-n06)

Hold a completed result while the receiver is busy. Deliver it once when the receiver resumes.

Other plans · [MA-READ-SENSE](MA-READ-SENSE.md)

**RTL Implementation** · full · [rtl/hbf/hbf_cmd.sv L183](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L183) · [rtl/hbf/hbf_cmd.sv L194](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L194)

**Verification** · [V-nand-N06](../trace/V-nand-N06.md) · pass · 2/2 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N06)

- all.every_cycle · [every_cycle](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N06
- all.held_back · [held_back](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N06

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

Design mapping

- `rtl/hbf/hbf_cmd.sv` → hbf_cmd (block)

### IP-nand-N07

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N07](../trace/IP-nand-N07.md) → **MA-COMMAND** · primary · SS-COMMAND

[nand/N07 · Hand control from startup to normal operation](../sdd/NAND.md#ip-nand-n07)

Let the boot engine finish its last command before the normal scheduler takes over.

**RTL Implementation** · full · [rtl/hbf/hbf_cmd.sv L143](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L143) · [rtl/hbf/hbf_cmd.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L170) · [rtl/hbf/hbf_cmd.sv L213](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L213)

**Verification** · [V-nand-N07](../trace/V-nand-N07.md) · pass · 1/1 criteria passed · 3 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N07)

- all.traffic · [traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N07

**PnR** · Physical scope for this IP

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · accepted · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

Design mapping

- `rtl/hbf/hbf_cmd.sv` → hbf_cmd (block)

### IP-nand-N08

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N08](../trace/IP-nand-N08.md) → **MA-COMMAND** · primary · SS-COMMAND

[nand/N08 · Resume work after the core resets](../sdd/NAND.md#ip-nand-n08)

Clear stale work, restore ownership and verify the first new command completes correctly.

**RTL Implementation** · full · [rtl/hbf/hbf_cmd.sv L247](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L247) · [rtl/hbf/hbf_cmd.sv L254](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L254)

**Verification** · [V-nand-N08](../trace/V-nand-N08.md) · pass · 2/2 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N08)

- all.reset_of_the_core_dies · [reset_of_the_core_dies](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N08
- all.resets · [resets](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N08

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-media](../trace/PNR-media.md) · separate

Design mapping

- `rtl/hbf/hbf_cmd.sv` → hbf_cmd (block)

### IP-nand-N09

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N09](../trace/IP-nand-N09.md) → **MA-COMMAND** · primary · SS-COMMAND

[nand/N09 · Isolate a plane that stops responding](../sdd/NAND.md#ip-nand-n09)

Report the timeout, keep healthy planes working and verify recovery before using the plane again.

**RTL Implementation** · partial · [rtl/hbf/hbf_boot.sv L393](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L393) · [rtl/hbf/hbf_cmd.sv L254](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L254)

**Verification** · [V-nand-N09](../trace/V-nand-N09.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N09)

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-media](../trace/PNR-media.md) · separate

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)
- `rtl/hbf/hbf_cmd.sv` → hbf_cmd (block)

### IP-hbf-nand_cmd

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-hbf-nand_cmd](../trace/IP-hbf-nand_cmd.md) → **MA-COMMAND** · primary · SS-COMMAND

[need/nand_cmd · Schedule flash operations without collisions](../sdd/HBF.md#ip-hbf-nand_cmd)

Compete reads, programs and erases at the busy boundary. No command may run twice or claim a plane that is already in use.

**RTL Implementation** · full · [rtl/hbf/hbf_cmd.sv L126](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L126) · [rtl/hbf/hbf_cmd.sv L228](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L228) · [rtl/hbf/hbf_wr_pln.sv L165](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L165)

**Verification** · [V-hbf-nand_cmd](../trace/V-hbf-nand_cmd.md) · gap · 4/6 criteria passed · 13 evidence records · [Revalidation · unchanged](../../sdd.html#need/nand_cmd)

- clause/nand_cmd_694 · [traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under need/nand_cmd
- clause/nand_cmd_698_2 · [test/tb/hbf_wr/test_hbf_wr.py::limits](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/nand_cmd
- clause/nand_cmd_698_2 · [test/tb/hbf_wr/test_hbf_wr.py::limits_moving](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/nand_cmd
- clause/nand_cmd_698_3 · [never_shut_out](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under need/nand_cmd
- clause/nand_cmd_698_3 · [reads_first](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under need/nand_cmd
- clause/nand_cmd_699 · [test/tb/hbf_wr/test_hbf_wr.py::erase_fails](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/nand_cmd
- clause/nand_cmd_699 · [test/tb/hbf_wr/test_hbf_wr.py::program_fails](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/nand_cmd

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

Design mapping

- `rtl/hbf/hbf_cmd.sv` → hbf_cmd (block)
- `rtl/hbf/hbf_wr_ld.sv` → hbf_dat (enclosing)
- `rtl/hbf/hbf_wr_pln.sv` → hbf_dat (enclosing)

### IP-tsv-T02

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T02](../trace/IP-tsv-T02.md) → **MA-COMMAND** · shared · SS-COMMAND

[tsv/T02 · Keep a stalled command intact](../sdd/TSV.md#ip-tsv-t02)

Hold each request through a stall and verify that it reaches the selected die exactly once.

Other plans · [MA-TSV-DATA](MA-TSV-DATA.md)

**RTL Implementation** · full · [rtl/hbf/hbf_die_chain.sv L103](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L103) · [rtl/hbf/hbf_die_pins.sv L61](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L61)

**Verification** · [V-tsv-T02](../trace/V-tsv-T02.md) · pass · 1/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T02)

- vertical.stalls · [stalls](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under tsv/T02

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_die_pins](../trace/PNR-hbf_die_pins.md) · accepted · [Historical accepted · hbf_die_pins_asap7_1000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L66)

- [PNR-package](../trace/PNR-package.md) · separate

Design mapping

- `rtl/hbf/hbf_die_pins.sv` → hbf_die_pins (block)
