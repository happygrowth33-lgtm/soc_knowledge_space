# NAND correction margin

[All plans](index.md) · [MA-PROPOSED-MARGIN in the dashboard](../../index.html#ma/MA-PROPOSED-MARGIN) · Proposed · Revision `cd8110a077fe`

## Micro Architecture Planning

**Interface** · Page layout and correction engine

Budget spare bytes and compare candidate codes on identical errors. Retain page version throughout retry.

**Control, limits and open checks** · Quantify BCH and LDPC correction, latency and area tradeoffs. Specify firmware actions on exhaustion.

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-NAND-ECC-01

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-MARGIN](../trace/SS-MARGIN.md) → [IP-NAND-ECC-01](../trace/IP-NAND-ECC-01.md) → **MA-PROPOSED-MARGIN** · proposed · SS-MARGIN

[NAND-ECC-01 · Make room for error correction](../sdd/NAND.md#ip-nand-ecc-01)

A 4 KiB page holds 64 codewords. Each needs eight extra bytes. Reject layouts with less than 512 spare bytes plus any required metadata.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-ECC-01](../trace/V-NAND-ECC-01.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-ECC-01)

**PnR** · Physical scope for this IP

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · not_run · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

- [PNR-hbf_ecc_dec](../trace/PNR-hbf_ecc_dec.md) · not_run · [Historical accepted · hbf_ecc_dec_asap7_900_TAG_W7_cg_hard_d2](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L56)

- [PNR-media](../trace/PNR-media.md) · external

### IP-NAND-ECC-02

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-MARGIN](../trace/SS-MARGIN.md) → [IP-NAND-ECC-02](../trace/IP-NAND-ECC-02.md) → **MA-PROPOSED-MARGIN** · proposed · SS-MARGIN

[NAND-ECC-02 · Compare BCH and LDPC on the same errors](../sdd/NAND.md#ip-nand-ecc-02)

Measure the remaining error rate, read overhead, area, energy and latency on identical error traces before choosing a code.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-ECC-02](../trace/V-NAND-ECC-02.md) · conditional · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-ECC-02)

**PnR** · Physical scope for this IP

- [PNR-hbf_ecc_dec](../trace/PNR-hbf_ecc_dec.md) · not_run · [Historical accepted · hbf_ecc_dec_asap7_900_TAG_W7_cg_hard_d2](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L56)

- [PNR-missing](../trace/PNR-missing.md) · unallocated

### IP-NAND-ECC-03

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-MARGIN](../trace/SS-MARGIN.md) → [IP-NAND-ECC-03](../trace/IP-NAND-ECC-03.md) → **MA-PROPOSED-MARGIN** · proposed · SS-MARGIN

[NAND-ECC-03 · Keep retries on the same page version](../sdd/NAND.md#ip-nand-ecc-03)

Move the page between attempts. A host retry must restart or report the change if the version changes. One of 64 transfers still returned 0x4 in the earlier test.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-ECC-03](../trace/V-NAND-ECC-03.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · review](../../sdd.html#NAND-ECC-03)

**KV260** · K26-RETRY · [Scenario · physical log](../../runs/2026-12-29-retry/fpga/board.log) · Exercised four page invalidation cases during host retry. Still open · Page generation, data comparison, eviction and reset remain open on hardware. · [Timing](../../runs/2026-12-29-retry/fpga/timing.rpt)

**PnR** · Physical scope for this IP

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · not_run · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

- [PNR-hbf_rd_dir](../trace/PNR-hbf_rd_dir.md) · not_run · [Historical accepted · hbf_rd_dir_asap7_900_PL_LG7NP_Q0LAT_Q0_cg_hard_p3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L55) · The read plane now handles retries and read ownership differently. · FF Setup open (cloud_local_both_ff) / SS Setup open (cloud_local_both_ss)

- [PNR-hbf_wr_dir](../trace/PNR-hbf_wr_dir.md) · not_run · [Historical accepted · hbf_wr_dir_asap7_900_cg_hard_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L57) · The signal that confirms a mapping update has changed.

### IP-NAND-ECC-04

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-MARGIN](../trace/SS-MARGIN.md) → [IP-NAND-ECC-04](../trace/IP-NAND-ECC-04.md) → **MA-PROPOSED-MARGIN** · proposed · SS-MARGIN

[NAND-ECC-04 · Tell firmware what to do after a read error](../sdd/NAND.md#ip-nand-ecc-04)

Distinguish a corrected read, a request to retry and lost data. Check that firmware treats read and write code 0x4 differently.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-ECC-04](../trace/V-NAND-ECC-04.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-ECC-04)

**PnR** · Physical scope for this IP

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · not_run · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

- [PNR-hbf_rd_port](../trace/PNR-hbf_rd_port.md) · not_run · [Historical accepted · hbf_rd_port_asap7_900_PL_LG7XD3_cg_hard_p3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L54)

- [PNR-software](../trace/PNR-software.md) · not_applicable
