# Array throughput sizing

[All plans](index.md) · [MA-PROPOSED-SUPPLY in the dashboard](../../index.html#ma/MA-PROPOSED-SUPPLY) · Proposed · Revision `7a5c36efab6f`

## Micro Architecture Planning

**Interface** · Independent planes and channel scheduler

Estimate usable plane concurrency from sense time, overlap and per-transfer overhead.

**Control, limits and open checks** · Measure all 16 channels at the same time for each grade and compare against the sizing estimate.

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-NAND-BW-01

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-SUPPLY](../trace/SS-SUPPLY.md) → [IP-NAND-BW-01](../trace/IP-NAND-BW-01.md) → **MA-PROPOSED-SUPPLY** · proposed · SS-SUPPLY

[NAND-BW-01 · How many planes can feed one channel?](../sdd/NAND.md#ip-nand-bw-01)

For 192 GB/s with 4 KiB pages, a 2 µs read needs at least 94 independent planes. At 3 µs it needs 141. A channel with 128 planes falls short in the second case.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-BW-01](../trace/V-NAND-BW-01.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-BW-01)

**PnR** · Physical scope for this IP

- [PNR-hbf_rd_core](../trace/PNR-hbf_rd_core.md) · not_run · [Historical clock tree · hbf_rd_core_asap7_1000_cg_c3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L40) · Check timing again for the read directory.

- [PNR-model](../trace/PNR-model.md) · not_applicable

### IP-NAND-BW-02

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-SUPPLY](../trace/SS-SUPPLY.md) → [IP-NAND-BW-02](../trace/IP-NAND-BW-02.md) → **MA-PROPOSED-SUPPLY** · proposed · SS-SUPPLY

[NAND-BW-02 · Overlap reads across independent planes](../sdd/NAND.md#ip-nand-bw-02)

Stall one logical unit. Check that another unit can make progress while shared buses, buffers and busy planes have only one owner.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-BW-02](../trace/V-NAND-BW-02.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · review](../../sdd.html#NAND-BW-02)

**KV260** · K26-SLICE0 · [Component · physical log](../../runs/2026-12-31-slice0/fpga/board.log) · The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. Still open · Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. · [Timing](../../runs/2026-12-31-slice0/fpga/timing.rpt)

**KV260** · K26-SLICEQ · [Component · physical log](../../runs/2026-12-31-sliceq/fpga/board.log) · The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. Still open · Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. · [Timing](../../runs/2026-12-31-sliceq/fpga/timing.rpt)

**KV260** · K26-PICK0 · [Component · physical log](../../runs/2026-12-31-pick0/fpga/board.log) · The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. Still open · Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. · [Timing](../../runs/2026-12-31-pick0/fpga/timing.rpt)

**KV260** · K26-CAPQ · [Component · physical log](../../runs/2026-12-31-capq/fpga/board.log) · The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. Still open · Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. · [Timing](../../runs/2026-12-31-capq/fpga/timing.rpt)

**KV260** · K26-TAGQ · [Component · physical log](../../runs/2026-12-31-tagq/fpga/board.log) · The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. Still open · Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. · [Timing](../../runs/2026-12-31-tagq/fpga/timing.rpt)

**KV260** · K26-DUOQ · [Component · physical log](../../runs/2026-12-31-duoq/fpga/board.log) · The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. Still open · Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. · [Timing](../../runs/2026-12-31-duoq/fpga/timing.rpt)

**KV260** · K26-TILEQ · [Component · physical log](../../runs/2026-12-31-tileq/fpga/board.log) · The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. Still open · Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. · [Timing](../../runs/2026-12-31-tileq/fpga/timing.rpt)

**KV260** · K26-TILE · [Component · physical log](../../runs/2026-12-31-tile/fpga/board.log) · The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. Still open · Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. · [Timing](../../runs/2026-12-31-tile/fpga/timing.rpt)

**KV260** · K26-DIRECT · [Component · physical log](../../runs/2026-12-31-direct/fpga/board.log) · The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. Still open · Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. · [Timing](../../runs/2026-12-31-direct/fpga/timing.rpt)

**KV260** · K26-RESET · [Component · physical log](../../runs/2026-12-31-reset/fpga/board.log) · The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. Still open · Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. · [Timing](../../runs/2026-12-31-reset/fpga/timing.rpt)

**KV260** · K26-STRESS · [Component · physical log](../../runs/2026-12-30-cloud/fpga/board.log) · The probe exercised 32 planes and checked stalled grant payloads through retry and transfer. Still open · Measure bus ownership, independent physical LUN progress and sustained throughput with a stalled LUN. · [Timing](../../runs/2026-12-30-cloud/fpga/timing.rpt)

**KV260** · K26-GRANT · [Component · physical log](../../runs/2026-12-30-directory/fpga/board.log) · Exercised 32 independent planes, queue drain and bypass for 64 seeds. Still open · Test physical NAND units and bus ownership under a controlled long stall. · [Timing](../../runs/2026-12-30-directory/fpga/timing.rpt)

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · not_run · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · not_run · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

- [PNR-hbf_rd_dir](../trace/PNR-hbf_rd_dir.md) · not_run · [Historical accepted · hbf_rd_dir_asap7_900_PL_LG7NP_Q0LAT_Q0_cg_hard_p3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L55) · The read plane now handles retries and read ownership differently. · FF Setup open (cloud_local_both_ff) / SS Setup open (cloud_local_both_ss)

### IP-NAND-BW-03

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-SUPPLY](../trace/SS-SUPPLY.md) → [IP-NAND-BW-03](../trace/IP-NAND-BW-03.md) → **MA-PROPOSED-SUPPLY** · proposed · SS-SUPPLY

[NAND-BW-03 · Measure all 16 channels at once](../sdd/NAND.md#ip-nand-bw-03)

Count useful completed bytes over the same interval. Each channel must sustain 192 GB/s for a total of 3,072 GB/s. Exclude retries, headers and padding.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-BW-03](../trace/V-NAND-BW-03.md) · blocked · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-BW-03)

**PnR** · Physical scope for this IP

- [PNR-hbf_base_die_ch](../trace/PNR-hbf_base_die_ch.md) · not_run · [Historical clock tree · hbf_base_die_ch_asap7_1000_STAGES0_t5](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L48) · Repeat the integration test after changes to the read and write paths.

- [PNR-hbf_base_die_fdi](../trace/PNR-hbf_base_die_fdi.md) · not_run · [Historical accepted · hbf_base_die_fdi_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L68)

- [PNR-system](../trace/PNR-system.md) · external

### IP-NAND-BW-04

[ARD-08](../trace/ARD-08.md) → [SOC-08](../trace/SOC-08.md) → [SS-SUPPLY](../trace/SS-SUPPLY.md) → [IP-NAND-BW-04](../trace/IP-NAND-BW-04.md) → **MA-PROPOSED-SUPPLY** · proposed · SS-SUPPLY

[NAND-BW-04 · Check the supported speed grades](../sdd/NAND.md#ip-nand-bw-04)

Verify the advertised stack height and link speed for each grade. The three peak targets are 384, 1,536 and 3,072 GB/s per stack.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-NAND-BW-04](../trace/V-NAND-BW-04.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#NAND-BW-04)

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · not_run · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · not_run · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)
