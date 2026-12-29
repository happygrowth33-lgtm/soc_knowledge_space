# NAND service life policy

[All plans](index.md) · [MA-PROPOSED-LIFE in the dashboard](../../index.html#ma/MA-PROPOSED-LIFE) · Proposed · Revision `672e32a7467d`

## Micro Architecture Planning

**Interface** · Refresh schedule and health telemetry

Combine wear and temperature records with refresh work and map checkpoints. Report health to firmware.

**Control, limits and open checks** · Interrupt a checkpoint and measure sustained bandwidth at the hot operating point.

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-NAND-LIFE-01

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-LIFE](../trace/SS-LIFE.md) → [IP-NAND-LIFE-01](../trace/IP-NAND-LIFE-01.md) → **MA-PROPOSED-LIFE** · proposed · SS-LIFE

[NAND-LIFE-01 · Refresh data before wear affects reads](../sdd/NAND.md#ip-nand-life-01)

Measure errors over temperature, erase cycles, age and repeated reads. Set a refresh point with margin for the worst supported conditions.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-LIFE-01](../trace/V-NAND-LIFE-01.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-LIFE-01)

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · not_run · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · not_run · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

- [PNR-media](../trace/PNR-media.md) · external

### IP-NAND-LIFE-02

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-LIFE](../trace/SS-LIFE.md) → [IP-NAND-LIFE-02](../trace/IP-NAND-LIFE-02.md) → **MA-PROPOSED-LIFE** · proposed · SS-LIFE

[NAND-LIFE-02 · Preserve the map through power loss](../sdd/NAND.md#ip-nand-life-02)

Interrupt the move before each commit point. Reboot with one complete mapping and verify that firmware receives the last-spare warning.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-LIFE-02](../trace/V-NAND-LIFE-02.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-LIFE-02)

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · not_run · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · not_run · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

- [PNR-hbf_wr_ctl](../trace/PNR-hbf_wr_ctl.md) · not_run · [Historical accepted · hbf_wr_ctl_asap7_1000_cg_v2_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L41) · Check the write directory connections and timing.

### IP-NAND-LIFE-03

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-LIFE](../trace/SS-LIFE.md) → [IP-NAND-LIFE-03](../trace/IP-NAND-LIFE-03.md) → **MA-PROPOSED-LIFE** · proposed · SS-LIFE

[NAND-LIFE-03 · Measure bandwidth after the stack warms up](../sdd/NAND.md#ip-nand-life-03)

Run error correction, refresh and retries together. Record temperature, power and useful throughput before and after the temperature settles.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-LIFE-03](../trace/V-NAND-LIFE-03.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-LIFE-03)

**PnR** · Physical scope for this IP

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · not_run · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

- [PNR-package](../trace/PNR-package.md) · external

### IP-NAND-LIFE-04

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-LIFE](../trace/SS-LIFE.md) → [IP-NAND-LIFE-04](../trace/IP-NAND-LIFE-04.md) → **MA-PROPOSED-LIFE** · proposed · SS-LIFE

[NAND-LIFE-04 · Give firmware a clear health report](../sdd/NAND.md#ip-nand-life-04)

Read the geometry, selected speed and error counters after each reset. Clear only serviced interrupt bits and preserve the separate temperature history.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-LIFE-04](../trace/V-NAND-LIFE-04.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-LIFE-04)

**PnR** · Physical scope for this IP

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · not_run · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

- [PNR-software](../trace/PNR-software.md) · not_applicable
