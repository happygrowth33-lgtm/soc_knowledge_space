# NAND device bring-up

[All plans](index.md) · [MA-PROPOSED-ONFI in the dashboard](../../index.html#ma/MA-PROPOSED-ONFI) · Proposed · Revision `487bbc3ae799`

## Micro Architecture Planning

**Interface** · Parameter page and ready pin

Validate device features, select a common speed and train before enabling writes.

**Control, limits and open checks** · Normalize bandwidth units and sweep ready timing at the selected boundary.

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-NAND-ONFI-01

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-ONFI](../trace/SS-ONFI.md) → [IP-NAND-ONFI-01](../trace/IP-NAND-ONFI-01.md) → **MA-PROPOSED-ONFI** · proposed · SS-ONFI

[NAND-ONFI-01 · Check the device before enabling writes](../sdd/NAND.md#ip-nand-onfi-01)

Validate the ONFI signature, revision and checksum on each parameter page. Block writes and erases if no trustworthy copy remains.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-ONFI-01](../trace/V-NAND-ONFI-01.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-ONFI-01)

**PnR** · Physical scope for this IP

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · not_run · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

- [PNR-missing](../trace/PNR-missing.md) · unallocated

### IP-NAND-ONFI-02

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-ONFI](../trace/SS-ONFI.md) → [IP-NAND-ONFI-02](../trace/IP-NAND-ONFI-02.md) → **MA-PROPOSED-ONFI** · proposed · SS-ONFI

[NAND-ONFI-02 · Train at a speed both ends support](../sdd/NAND.md#ip-nand-onfi-02)

Try up to 4,800 MT/s only on a compatible ONFI 6.0 device. For an 8-bit bus, 4.8 GB/s is the raw ceiling before overhead.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-ONFI-02](../trace/V-NAND-ONFI-02.md) · conditional · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-ONFI-02)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · unallocated

- [PNR-phy](../trace/PNR-phy.md) · external

### IP-NAND-ONFI-03

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-ONFI](../trace/SS-ONFI.md) → [IP-NAND-ONFI-03](../trace/IP-NAND-ONFI-03.md) → **MA-PROPOSED-ONFI** · proposed · SS-ONFI

[NAND-ONFI-03 · Compare interfaces in the same units](../sdd/NAND.md#ip-nand-onfi-03)

Keep ONFI, Toggle DDR and the HBF core bus separate. A pin transfer rate alone cannot tell us how long a cell read takes.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-ONFI-03](../trace/V-NAND-ONFI-03.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-ONFI-03)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · unallocated

- [PNR-model](../trace/PNR-model.md) · not_applicable

### IP-NAND-ONFI-04

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-ONFI](../trace/SS-ONFI.md) → [IP-NAND-ONFI-04](../trace/IP-NAND-ONFI-04.md) → **MA-PROPOSED-ONFI** · proposed · SS-ONFI

[NAND-ONFI-04 · Check the ready signal at timing limits](../sdd/NAND.md#ip-nand-onfi-04)

Try reads, programs, erases and resets just before and after each timing limit. Reject early completions and unintended repeats.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-ONFI-04](../trace/V-NAND-ONFI-04.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-ONFI-04)

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · not_run · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_wr_ctl](../trace/PNR-hbf_wr_ctl.md) · not_run · [Historical accepted · hbf_wr_ctl_asap7_1000_cg_v2_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L41) · Check the write directory connections and timing.

- [PNR-media](../trace/PNR-media.md) · external
