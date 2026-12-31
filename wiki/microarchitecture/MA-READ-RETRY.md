# Read retry and remap

[All plans](index.md) · [MA-READ-RETRY in the dashboard](../../index.html#ma/MA-READ-RETRY) · Draft · Revision `c61a9c07562c`

## Micro Architecture Planning

**Interface** · Read plane and block lookup

Resolve the physical page for each attempt. Change sense level under a bounded retry policy while retaining the original request.

**Control, limits and open checks** · Arbitrate host and device retries. Move the page between attempts and check the final copy, count and status.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_read.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-nand-N29

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-nand-N29](../trace/IP-nand-N29.md) → **MA-READ-RETRY** · primary · SS-READ-RETRY

[nand/N29 · Coordinate retries between the host and device](../sdd/NAND.md#ip-nand-n29)

Check the read level and stopping rule for both retry modes. Report the final outcome to the right requester.

**RTL Implementation** · full · [rtl/hbf/hbf_rd_plane.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L118) · [rtl/hbf/hbf_rd_plane.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L170)

**Verification** · [V-nand-N29](../trace/V-nand-N29.md) · pass · 4/4 criteria passed · 9 evidence records · [Revalidation · required](../../sdd.html#nand/N29)

- clause/retry_2226_2 · [test/tb/hbf/test_hbf_read.py::retry_by_base_die](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/retry
- clause/retry_2226_3 · [test/tb/hbf_csr/test_regs.py::settings_reach_their_places](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/retry
- clause/retry_2341 · [test/tb/hbf/test_hbf_read.py::retry_by_base_die](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/retry
- clause/retry_2341 · [test/tb/hbf/test_hbf_read.py::retry_by_host](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/retry
- clause/retry_2380 · [test/tb/hbf/test_hbf_read.py::retry_by_host](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/retry

**KV260** · K26-SLICE0 · [Scenario · physical log](../../runs/2026-12-31-slice0/fpga/board.log) · For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. Still open · Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. · [Timing](../../runs/2026-12-31-slice0/fpga/timing.rpt)

**KV260** · K26-SLICEQ · [Scenario · physical log](../../runs/2026-12-31-sliceq/fpga/board.log) · For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. Still open · Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. · [Timing](../../runs/2026-12-31-sliceq/fpga/timing.rpt)

**KV260** · K26-PICK0 · [Scenario · physical log](../../runs/2026-12-31-pick0/fpga/board.log) · For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. Still open · Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. · [Timing](../../runs/2026-12-31-pick0/fpga/timing.rpt)

**KV260** · K26-CAPQ · [Scenario · physical log](../../runs/2026-12-31-capq/fpga/board.log) · For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. Still open · Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. · [Timing](../../runs/2026-12-31-capq/fpga/timing.rpt)

**KV260** · K26-TAGQ · [Scenario · physical log](../../runs/2026-12-31-tagq/fpga/board.log) · For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. Still open · Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. · [Timing](../../runs/2026-12-31-tagq/fpga/timing.rpt)

**KV260** · K26-DUOQ · [Scenario · physical log](../../runs/2026-12-31-duoq/fpga/board.log) · For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. Still open · Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. · [Timing](../../runs/2026-12-31-duoq/fpga/timing.rpt)

**KV260** · K26-TILEQ · [Scenario · physical log](../../runs/2026-12-31-tileq/fpga/board.log) · For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. Still open · Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. · [Timing](../../runs/2026-12-31-tileq/fpga/timing.rpt)

**KV260** · K26-TILE · [Scenario · physical log](../../runs/2026-12-31-tile/fpga/board.log) · For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. Still open · Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. · [Timing](../../runs/2026-12-31-tile/fpga/timing.rpt)

**KV260** · K26-DIRECT · [Scenario · physical log](../../runs/2026-12-31-direct/fpga/board.log) · For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. Still open · Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. · [Timing](../../runs/2026-12-31-direct/fpga/timing.rpt)

**KV260** · K26-RESET · [Scenario · physical log](../../runs/2026-12-31-reset/fpga/board.log) · For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. Still open · Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. · [Timing](../../runs/2026-12-31-reset/fpga/timing.rpt)

**KV260** · K26-STRESS · [Scenario · physical log](../../runs/2026-12-30-cloud/fpga/board.log) · For 512 seeds the directory discarded cancelled offers, retried the right buffer once and stopped after success. Still open · Check exhausted retries, host-directed levels, terminal errors and requester-visible data in the full path. · [Timing](../../runs/2026-12-30-cloud/fpga/timing.rpt)

**KV260** · K26-GRANT · [Component · physical log](../../runs/2026-12-30-directory/fpga/board.log) · Checked the requested read level on 64 buffers under stalls. Still open · This probe did not inject a bad fill or exhaust the retry limit. · [Timing](../../runs/2026-12-30-directory/fpga/timing.rpt)

**KV260** · K26-RETRY · [Scenario · physical log](../../runs/2026-12-29-retry/fpga/board.log) · 16 synthetic plane outcomes and four host invalidations. Still open · Verify the returned payload and terminal status at the host interface. · [Timing](../../runs/2026-12-29-retry/fpga/timing.rpt)

**PnR** · Physical scope for this IP

- [PNR-hbf_rd_core](../trace/PNR-hbf_rd_core.md) · clock tree · [Historical clock tree · hbf_rd_core_asap7_1000_cg_c3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L40) · Check timing again for the read directory.

- [PNR-hbf_rd_dir](../trace/PNR-hbf_rd_dir.md) · accepted · [Historical accepted · hbf_rd_dir_asap7_900_PL_LG7NP_Q0LAT_Q0_cg_hard_p3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L55) · The read plane now handles retries and read ownership differently. · FF Setup open (cloud_local_both_ff) / SS Setup open (cloud_local_both_ss)

Design mapping

- `rtl/hbf/hbf_rd_plane.sv` → hbf_rd_core (enclosing)

### IP-nand-N30

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-nand-N30](../trace/IP-nand-N30.md) → **MA-READ-RETRY** · primary · SS-READ-RETRY

[nand/N30 · Read the right copy when a page moves](../sdd/NAND.md#ip-nand-n30)

If a page moves during a retry, keep reading the same version or restart safely. Never report a healthy page as lost or return data from another version.

Other plans · [MA-FAULT](MA-FAULT.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_blk_look.sv L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_look.sv#L72) · [rtl/hbf/hbf_rd_plane.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L170)

**Verification** · [V-nand-N30](../trace/V-nand-N30.md) · blocked · 0/2 criteria passed · 0 evidence records · [Revalidation · required](../../sdd.html#nand/N30)

**KV260** · K26-RETRY · [Scenario · physical log](../../runs/2026-12-29-retry/fpga/board.log) · Checked the host retry state after four invalidations covering the same page, a neighbour, the same block and a different block. Still open · The replacement payload was checked over 64 beats in simulation. Exercise a real move and compare the payload on hardware. · [Timing](../../runs/2026-12-29-retry/fpga/timing.rpt)

**PnR** · Physical scope for this IP

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

- [PNR-hbf_rd_dir](../trace/PNR-hbf_rd_dir.md) · accepted · [Historical accepted · hbf_rd_dir_asap7_900_PL_LG7NP_Q0LAT_Q0_cg_hard_p3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L55) · The read plane now handles retries and read ownership differently. · FF Setup open (cloud_local_both_ff) / SS Setup open (cloud_local_both_ss)

- [PNR-hbf_wr_ctl](../trace/PNR-hbf_wr_ctl.md) · accepted · [Historical accepted · hbf_wr_ctl_asap7_1000_cg_v2_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L41) · Check the write directory connections and timing.

- [PNR-hbf_wr_dir](../trace/PNR-hbf_wr_dir.md) · accepted · [Historical accepted · hbf_wr_dir_asap7_900_cg_hard_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L57) · The signal that confirms a mapping update has changed.

Design mapping

- `rtl/hbf/hbf_blk_look.sv` → hbf_blk (enclosing)
- `rtl/hbf/hbf_rd_plane.sv` → hbf_rd_core (enclosing)

### IP-hbf-bad_blocks

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-hbf-bad_blocks](../trace/IP-hbf-bad_blocks.md) → **MA-READ-RETRY** · shared · SS-READ-RETRY

[need/bad_blocks · Replace bad blocks and report any loss of capacity](../sdd/HBF.md#ip-hbf-bad_blocks)

Handle factory defects and failures during use. Assign each spare once and report retired addresses when spares run out.

Other plans · [MA-BLOCK](MA-BLOCK.md)

**RTL Implementation** · full · [rtl/hbf/hbf_blk_eng.sv L153](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L153) · [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172) · [rtl/hbf/hbf_blk_eng.sv L1223](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1223)

**Verification** · [V-hbf-bad_blocks](../trace/V-hbf-bad_blocks.md) · gap · 6/8 criteria passed · 13 evidence records · [Revalidation · unchanged](../../sdd.html#need/bad_blocks)

- clause/bad_blocks_2527 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_2529 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_5103 · [test/tb/hbf_blk/test_hbf_blk.py::random_traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_5103 · [test/tb/hbf_blk/test_hbf_blk.py::two_lost_pages](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_5213 · [test/tb/hbf_blk/test_hbf_blk.py::random_traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_5213 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_560 · [test/tb/hbf_blk/test_hbf_blk.py::host_levels](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_560 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks
- clause/bad_blocks_560_2 · [test/tb/hbf_blk/test_hbf_blk.py::jobs](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/bad_blocks

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)

### IP-hbf-retry

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-hbf-retry](../trace/IP-hbf-retry.md) → **MA-READ-RETRY** · primary · SS-READ-RETRY

[need/retry · Retry a read at a different voltage](../sdd/HBF.md#ip-hbf-retry)

Check both host and device retries. At every step, verify the requested level, retry limit, final status and returned data.

**RTL Implementation** · partial · [rtl/hbf/hbf_rd_plane.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L118) · [rtl/hbf/hbf_rd_plane.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L170)

**Verification** · [V-hbf-retry](../trace/V-hbf-retry.md) · gap · 7/8 criteria passed · 15 evidence records · [Revalidation · required](../../sdd.html#need/retry)

- clause/retry_1389 · [test/tb/hbf/test_hbf_read.py::stages_ahead](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/retry
- clause/retry_2226_2 · [test/tb/hbf/test_hbf_read.py::retry_by_base_die](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/retry
- clause/retry_2226_3 · [test/tb/hbf_csr/test_regs.py::settings_reach_their_places](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/retry
- clause/retry_2341 · [test/tb/hbf/test_hbf_read.py::retry_by_base_die](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/retry
- clause/retry_2341 · [test/tb/hbf/test_hbf_read.py::retry_by_host](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/retry
- clause/retry_2380 · [test/tb/hbf/test_hbf_read.py::retry_by_host](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/retry
- clause/retry_5086 · [test/tb/hbf/test_hbf_read.py::retry_by_host](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/retry
- clause/retry_5094 · [test/tb/hbf/test_hbf_read.py::retry_by_host](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/retry

**KV260** · K26-SLICE0 · [Scenario · physical log](../../runs/2026-12-31-slice0/fpga/board.log) · All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. Still open · The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. · [Timing](../../runs/2026-12-31-slice0/fpga/timing.rpt)

**KV260** · K26-SLICEQ · [Scenario · physical log](../../runs/2026-12-31-sliceq/fpga/board.log) · All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. Still open · The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. · [Timing](../../runs/2026-12-31-sliceq/fpga/timing.rpt)

**KV260** · K26-PICK0 · [Scenario · physical log](../../runs/2026-12-31-pick0/fpga/board.log) · All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. Still open · The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. · [Timing](../../runs/2026-12-31-pick0/fpga/timing.rpt)

**KV260** · K26-CAPQ · [Scenario · physical log](../../runs/2026-12-31-capq/fpga/board.log) · All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. Still open · The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. · [Timing](../../runs/2026-12-31-capq/fpga/timing.rpt)

**KV260** · K26-TAGQ · [Scenario · physical log](../../runs/2026-12-31-tagq/fpga/board.log) · All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. Still open · The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. · [Timing](../../runs/2026-12-31-tagq/fpga/timing.rpt)

**KV260** · K26-DUOQ · [Scenario · physical log](../../runs/2026-12-31-duoq/fpga/board.log) · All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. Still open · The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. · [Timing](../../runs/2026-12-31-duoq/fpga/timing.rpt)

**KV260** · K26-TILEQ · [Scenario · physical log](../../runs/2026-12-31-tileq/fpga/board.log) · All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. Still open · The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. · [Timing](../../runs/2026-12-31-tileq/fpga/timing.rpt)

**KV260** · K26-TILE · [Scenario · physical log](../../runs/2026-12-31-tile/fpga/board.log) · All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. Still open · The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. · [Timing](../../runs/2026-12-31-tile/fpga/timing.rpt)

**KV260** · K26-DIRECT · [Scenario · physical log](../../runs/2026-12-31-direct/fpga/board.log) · All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. Still open · The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. · [Timing](../../runs/2026-12-31-direct/fpga/timing.rpt)

**KV260** · K26-RESET · [Scenario · physical log](../../runs/2026-12-31-reset/fpga/board.log) · All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. Still open · The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. · [Timing](../../runs/2026-12-31-reset/fpga/timing.rpt)

**KV260** · K26-STRESS · [Scenario · physical log](../../runs/2026-12-30-cloud/fpga/board.log) · All 32,768 first fills failed as intended. The hardware checked a one-level increase and successful second fill on both buffers of all 32 planes. Still open · The probe models the flash response. It does not measure physical voltage, payload integrity, host mode or retry exhaustion. · [Timing](../../runs/2026-12-30-cloud/fpga/timing.rpt)

**KV260** · K26-GRANT · [Component · physical log](../../runs/2026-12-30-directory/fpga/board.log) · Checked stage propagation during 4,096 transfers. Still open · Exercise retry decisions and physical voltage selection. · [Timing](../../runs/2026-12-30-directory/fpga/timing.rpt)

**KV260** · K26-RETRY · [Scenario · physical log](../../runs/2026-12-29-retry/fpga/board.log) · Checked retry decisions in 16 controlled plane outcomes, including writer contention. Still open · Measure voltage changes on a flash device and check returned bytes. · [Timing](../../runs/2026-12-29-retry/fpga/timing.rpt)

**PnR** · Physical scope for this IP

- [PNR-hbf_rd_core](../trace/PNR-hbf_rd_core.md) · clock tree · [Historical clock tree · hbf_rd_core_asap7_1000_cg_c3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L40) · Check timing again for the read directory.

- [PNR-hbf_rd_dir](../trace/PNR-hbf_rd_dir.md) · accepted · [Historical accepted · hbf_rd_dir_asap7_900_PL_LG7NP_Q0LAT_Q0_cg_hard_p3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L55) · The read plane now handles retries and read ownership differently. · FF Setup open (cloud_local_both_ff) / SS Setup open (cloud_local_both_ss)

Design mapping

- `rtl/hbf/hbf_rd_plane.sv` → hbf_rd_core (enclosing)
