# Candidate NAND devices

[All plans](index.md) · [MA-PROPOSED-PROFILE in the dashboard](../../index.html#ma/MA-PROPOSED-PROFILE) · Proposed · Revision `45ae1fe96788`

## Micro Architecture Planning

**Interface** · Device characterization and array model

Keep SLC, TLC, high-layer-count and low-latency device parameters separate in the array model.

**Control, limits and open checks** · Compare read, program and erase behavior, energy and latency under common conditions before selecting a profile.

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-NAND-REF-01

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-PROFILE](../trace/SS-PROFILE.md) → [IP-NAND-REF-01](../trace/IP-NAND-REF-01.md) → **MA-PROPOSED-PROFILE** · proposed · SS-PROFILE

[NAND-REF-01 · Check basic operations with SkyHigh SLC](../sdd/NAND.md#ip-nand-ref-01)

Use the 4 Gb S34ML04G3 as a reference for device discovery. A 4 KiB page has 256 spare bytes, too few for the current 512-byte error correction layout.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-REF-01](../trace/V-NAND-REF-01.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-REF-01)

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · external

- [PNR-model](../trace/PNR-model.md) · not_applicable

### IP-NAND-REF-02

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-PROFILE](../trace/SS-PROFILE.md) → [IP-NAND-REF-02](../trace/IP-NAND-REF-02.md) → **MA-PROPOSED-PROFILE** · proposed · SS-PROFILE

[NAND-REF-02 · Check what a 321-layer TLC die can support](../sdd/NAND.md#ip-nand-ref-02)

Use the published 1 Tb capacity for the SK hynix TLC die. Wait for the part number, timing and error data before configuring a device. Keep QLC settings separate.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-REF-02](../trace/V-NAND-REF-02.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-REF-02)

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · external

### IP-NAND-REF-03

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-PROFILE](../trace/SS-PROFILE.md) → [IP-NAND-REF-03](../trace/IP-NAND-REF-03.md) → **MA-PROPOSED-PROFILE** · proposed · SS-PROFILE

[NAND-REF-03 · Measure the power cost of a 375-layer die](../sdd/NAND.md#ip-nand-ref-03)

Use the SK hynix V10 announcement as a comparison point. Confirm energy per useful byte on matched workloads before assigning a power budget.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-REF-03](../trace/V-NAND-REF-03.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-REF-03)

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · external

- [PNR-package](../trace/PNR-package.md) · external

### IP-NAND-REF-04

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-PROFILE](../trace/SS-PROFILE.md) → [IP-NAND-REF-04](../trace/IP-NAND-REF-04.md) → **MA-PROPOSED-PROFILE** · proposed · SS-PROFILE

[NAND-REF-04 · Explore a 3 µs read with XL-FLASH](../sdd/NAND.md#ip-nand-ref-04)

KIOXIA reports a 3 µs average for the Gen3 prototype. Model that case separately until the page size, tail latency and independent plane count are known.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-REF-04](../trace/V-NAND-REF-04.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-REF-04)

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · external

- [PNR-model](../trace/PNR-model.md) · not_applicable

### IP-NAND-REF-05

[ARD-07](../trace/ARD-07.md) → [SOC-07](../trace/SOC-07.md) → [SS-PROFILE](../trace/SS-PROFILE.md) → [IP-NAND-REF-05](../trace/IP-NAND-REF-05.md) → **MA-PROPOSED-PROFILE** · proposed · SS-PROFILE

[NAND-REF-05 · Define what the HBF core die must deliver](../sdd/NAND.md#ip-nand-ref-05)

Start with a 4 KiB logical page, 128 independent planes per channel and a 2 µs sense time. Confirm the pins, timing and concurrency rules with the supplier.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-REF-05](../trace/V-NAND-REF-05.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-REF-05)

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · not_run · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · not_run · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

- [PNR-media](../trace/PNR-media.md) · external
