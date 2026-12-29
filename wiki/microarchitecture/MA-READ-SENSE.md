# Sense and transfer overlap

[All plans](index.md) · [MA-READ-SENSE in the dashboard](../../index.html#ma/MA-READ-SENSE) · Draft · Revision `786b7cfc0046`

## Micro Architecture Planning

**Interface** · NAND latches and read scheduler

Separate the latch receiving a new sense result from the one driving the current transfer.

**Control, limits and open checks** · Stretch transfer backpressure across a sense completion. Confirm that the first payload stays intact.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/planes.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-nand-N01

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N01](../trace/IP-nand-N01.md) → **MA-READ-SENSE** · shared · SS-READ-SENSE

[nand/N01 · Route commands to the correct core channel](../sdd/NAND.md#ip-nand-n01)

Use the low plane bit to select the channel. Preserve the row, read level and command fields.

Other plans · [MA-COMMAND](MA-COMMAND.md)

**RTL Implementation** · full · [rtl/hbf/hbf_cmd.sv L145](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L145) · [rtl/hbf/hbf_cmd.sv L162](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L162) · [rtl/hbf/hbf_cmd.sv L227](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L227)

**Verification** · [V-nand-N01](../trace/V-nand-N01.md) · pass · 2/2 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N01)

- all.every_cycle · [every_cycle](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N01
- all.traffic · [traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N01

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

Design mapping

- `rtl/hbf/hbf_cmd.sv` → hbf_cmd (block)

### IP-nand-N06

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-nand-N06](../trace/IP-nand-N06.md) → **MA-READ-SENSE** · shared · SS-READ-SENSE

[nand/N06 · Return each sensing result once](../sdd/NAND.md#ip-nand-n06)

Hold a completed result while the receiver is busy. Deliver it once when the receiver resumes.

Other plans · [MA-COMMAND](MA-COMMAND.md)

**RTL Implementation** · full · [rtl/hbf/hbf_cmd.sv L183](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L183) · [rtl/hbf/hbf_cmd.sv L194](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L194)

**Verification** · [V-nand-N06](../trace/V-nand-N06.md) · pass · 2/2 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N06)

- all.every_cycle · [every_cycle](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N06
- all.held_back · [held_back](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N06

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

Design mapping

- `rtl/hbf/hbf_cmd.sv` → hbf_cmd (block)

### IP-nand-N20

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N20](../trace/IP-nand-N20.md) → **MA-READ-SENSE** · primary · SS-READ-SENSE

[nand/N20 · Overlap sensing and data transfer safely](../sdd/NAND.md#ip-nand-n20)

Check the read latency and the two data latches. A new sense must leave a transfer in progress intact.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-nand-N20](../trace/V-nand-N20.md) · gap · 0/3 criteria passed · 3 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N20)

- misuse.misuse_5 · [misuse_5](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N20
- misuse.misuse_7 · [misuse_7](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N20
- nand.timing · [timing](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N20

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

### IP-tsv-T01

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T01](../trace/IP-tsv-T01.md) → **MA-READ-SENSE** · shared · SS-READ-SENSE

[tsv/T01 · Preserve bit order through the stack](../sdd/TSV.md#ip-tsv-t01)

Send known patterns in both directions and compare every bit at the receiving die.

Other plans · [MA-TSV-DATA](MA-TSV-DATA.md) · [MA-CORE](MA-CORE.md) · [MA-WR-PROG](MA-WR-PROG.md)

**RTL Implementation** · full · [rtl/hbf/hbf_die_chain.sv L75](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L75) · [rtl/hbf/hbf_die_chain.sv L87](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L87) · [rtl/hbf/hbf_die_pins.sv L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L66) · [rtl/hbf/hbf_die_pins.sv L74](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L74)

**Verification** · [V-tsv-T01](../trace/V-tsv-T01.md) · pass · 1/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T01)

- vertical.walking · [walking](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under tsv/T01

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_die_pins](../trace/PNR-hbf_die_pins.md) · accepted · [Historical accepted · hbf_die_pins_asap7_1000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L66)

- [PNR-package](../trace/PNR-package.md) · separate

Design mapping

- `rtl/hbf/hbf_die_pins.sv` → hbf_die_pins (block)
