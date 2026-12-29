# NAND geometry adapter

[All plans](index.md) · [MA-CORE in the dashboard](../../index.html#ma/MA-CORE) · Draft · Revision `932f6a68eeba`

## Micro Architecture Planning

**Interface** · Core pins and address decoder

Decode die, plane, block and page from the selected geometry. Reject out-of-range accesses before asserting a command.

**Control, limits and open checks** · Compare pin traces from both array models at the last valid address and first invalid address.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/planes.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-nand-N19

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N19](../trace/IP-nand-N19.md) → **MA-CORE** · primary · SS-CORE

[nand/N19 · Check the physical page and block layout](../sdd/NAND.md#ip-nand-n19)

Match the reported page, block and plane sizes to the device and to the address decoder.

**RTL Implementation** · partial · [rtl/hbf/hbf_base_die.sv L20](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L20) · [rtl/hbf/hbf_channel.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_channel.sv#L139)

**Verification** · [V-nand-N19](../trace/V-nand-N19.md) · gap · 0/2 criteria passed · 2 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N19)

- nand.contents_and_code · [contents_and_code](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N19
- nand.contents_from_a_file · [contents_from_a_file](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N19

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

### IP-nand-N25

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N25](../trace/IP-nand-N25.md) → **MA-CORE** · primary · SS-CORE

[nand/N25 · Reject addresses outside the flash array](../sdd/NAND.md#ip-nand-n25)

Exercise the last valid block and the first invalid one. Invalid requests must never reach a real block.

**RTL Implementation** · partial · [rtl/hbf/hbf_channel.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_channel.sv#L139)

**Verification** · [V-nand-N25](../trace/V-nand-N25.md) · gap · 0/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N25)

- wrong69.misuse_5 · [misuse_5](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N25

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

### IP-nand-N27

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N27](../trace/IP-nand-N27.md) → **MA-CORE** · primary · SS-CORE

[nand/N27 · Keep both NAND models consistent at the pins](../sdd/NAND.md#ip-nand-n27)

Replay the same commands against the two models and compare the pin timing and responses.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-nand-N27](../trace/V-nand-N27.md) · gap · 0/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N27)

- pair.same_pins · [same_pins](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N27

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

### IP-tsv-T01

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T01](../trace/IP-tsv-T01.md) → **MA-CORE** · shared · SS-CORE

[tsv/T01 · Preserve bit order through the stack](../sdd/TSV.md#ip-tsv-t01)

Send known patterns in both directions and compare every bit at the receiving die.

Other plans · [MA-TSV-DATA](MA-TSV-DATA.md) · [MA-READ-SENSE](MA-READ-SENSE.md) · [MA-WR-PROG](MA-WR-PROG.md)

**RTL Implementation** · full · [rtl/hbf/hbf_die_chain.sv L75](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L75) · [rtl/hbf/hbf_die_chain.sv L87](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L87) · [rtl/hbf/hbf_die_pins.sv L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L66) · [rtl/hbf/hbf_die_pins.sv L74](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L74)

**Verification** · [V-tsv-T01](../trace/V-tsv-T01.md) · pass · 1/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T01)

- vertical.walking · [walking](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under tsv/T01

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_die_pins](../trace/PNR-hbf_die_pins.md) · accepted · [Historical accepted · hbf_die_pins_asap7_1000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L66)

- [PNR-package](../trace/PNR-package.md) · separate

Design mapping

- `rtl/hbf/hbf_die_pins.sv` → hbf_die_pins (block)
