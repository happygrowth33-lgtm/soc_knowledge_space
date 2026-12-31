# Channel event capture

[All plans](index.md) · [MA-LOG in the dashboard](../../index.html#ma/MA-LOG) · Draft · Revision `d5fa21448830`

## Micro Architecture Planning

**Interface** · Health counters, logs and IRQ

Tag events with channel and severity. Expose latched causes and counter snapshots through the management path.

**Control, limits and open checks** · Race new events against clear and mask writes. Check attribution when two channels report together.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_channel.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-admin_log

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-admin_log](../trace/IP-hbf-admin_log.md) → **MA-LOG** · primary · SS-LOG

[need/admin_log · Keep accurate health and error logs](../sdd/HBF.md#ip-hbf-admin_log)

Compare event counts and timestamps with the injected events. Check saturation, snapshots and clearing while traffic continues.

**RTL Implementation** · full · [rtl/hbf/hbf_csr.sv L369](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L369) · [rtl/hbf/hbf_log.sv L258](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_log.sv#L258)

**Verification** · [V-hbf-admin_log](../trace/V-hbf-admin_log.md) · gap · 7/8 criteria passed · 13 evidence records · [Revalidation · unchanged](../../sdd.html#need/admin_log)

- clause/admin_log_1648 · [test/tb/hbf_csr/test_log.py::all_at_once](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_log
- clause/admin_log_1648 · [test/tb/hbf_csr/test_log.py::errors_of_all_sources](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_log
- clause/admin_log_1648 · [test/tb/hbf_csr/test_log.py::ring](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_log
- clause/admin_log_1648_2 · [test/tb/hbf_csr/test_log.py::reset_at_any_time](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_log
- clause/admin_log_1649 · [test/tb/hbf_csr/test_log.py::link_log](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_log
- clause/admin_log_1650 · [test/tb/hbf_csr/test_cmd.py::log_pages](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_log
- clause/admin_log_1650 · [test/tb/hbf_csr/test_log.py::snapshots_by_the_clock](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_log
- clause/admin_log_1650 · [test/tb/hbf_csr/test_log.py::telemetry](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_log
- clause/admin_log_1676 · [test/tb/hbf_csr/test_cmd.py::log_pages](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_log
- clause/admin_log_1676 · [test/tb/hbf_csr/test_cmd.py::random_commands](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_log
- clause/admin_log_1678 · [test/tb/hbf_csr/test_cmd.py::log_pages](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_log
- clause/admin_log_1678 · [test/tb/hbf_csr/test_cmd.py::random_commands](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_log
- clause/admin_log_1679 · [test/tb/hbf_csr/test_log.py::smart_log](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_log

**PnR** · Physical scope for this IP

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_csr.sv` → hbf_mgt (enclosing)
- `rtl/hbf/hbf_log.sv` → hbf_mgt (enclosing)

### IP-hbf-admin_ucie

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-admin_ucie](../trace/IP-hbf-admin_ucie.md) → **MA-LOG** · primary · SS-LOG

[need/admin_ucie · Count link errors on the right channel](../sdd/HBF.md#ip-hbf-admin_ucie)

Inject flit errors, retries and retraining. Compare the hardware counters with the events observed on each channel.

**RTL Implementation** · partial · [rtl/hbf/hbf_csr.sv L383](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L383) · [rtl/ucie/ucie_adapter_tx.sv L133](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_tx.sv#L133)

**Verification** · [V-hbf-admin_ucie](../trace/V-hbf-admin_ucie.md) · gap · 1/2 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#need/admin_ucie)

- clause/admin_ucie_1486 · [test/tb/hbf_csr/test_cmd.py::link_counters](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_ucie

**PnR** · Physical scope for this IP

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · clock tree · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

Design mapping

- `rtl/hbf/hbf_csr.sv` → hbf_mgt (enclosing)
- `rtl/ucie/ucie_adapter_tx.sv` → ucie_adapter_wrap (enclosing)

### IP-hbf-irq

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-irq](../trace/IP-hbf-irq.md) → **MA-LOG** · primary · SS-LOG

[need/irq · Notify the host when a channel needs attention](../sdd/HBF.md#ip-hbf-irq)

Trigger each interrupt source alone and in combination. Check masking, clearing and events that arrive while firmware services the interrupt.

**RTL Implementation** · full · [rtl/hbf/hbf_csr_regs.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L196) · [rtl/hbf/hbf_csr_regs.sv L204](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L204)

**Verification** · [V-hbf-irq](../trace/V-hbf-irq.md) · gap · 2/5 criteria passed · 2 evidence records · [Revalidation · unchanged](../../sdd.html#need/irq)

- clause/irq_2137 · [test/tb/hbf_csr/test_log.py::interrupt](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/irq
- clause/irq_2137_2 · [test/tb/hbf_csr/test_log.py::interrupt](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/irq

**PnR** · Physical scope for this IP

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)

### IP-hbf-read_status

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-READ](../trace/SS-READ.md) → [IP-hbf-read_status](../trace/IP-hbf-read_status.md) → **MA-LOG** · shared · SS-LOG

[need/read_status · Tell the host when read data is safe to use](../sdd/HBF.md#ip-hbf-read_status)

Distinguish a corrected read from lost data, a blocked request or an invalid address. Moving a page during a retry must never turn a good read into a loss report.

Other plans · [MA-READ-ECC](MA-READ-ECC.md)

**RTL Implementation** · full · [rtl/hbf/hbf_blk_look.sv L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_look.sv#L72) · [rtl/hbf/hbf_rd_port.sv L168](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L168) · [rtl/hbf/hbf_therm.sv L89](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L89)

**Verification** · [V-hbf-read_status](../trace/V-hbf-read_status.md) · blocked · 8/14 criteria passed · 17 evidence records · [Revalidation · required](../../sdd.html#need/read_status)

- clause/read_status_2325 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_status
- clause/read_status_2325 · [test/tb/hbf_blk/test_hbf_blk.py::spare_blocks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/read_status
- clause/read_status_2327 · [test/tb/hbf_csr/test_route.py::not_ready](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/read_status
- clause/read_status_2332 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_status
- clause/read_status_2341 · [test/tb/hbf/test_hbf_read.py::retry_by_base_die](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_status
- clause/read_status_2380 · [test/tb/hbf/test_hbf_read.py::retry_by_host](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_status
- clause/read_status_2387 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_status
- clause/read_status_2401 · [test/tb/hbf/test_hbf_read.py::throttle_severe](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_status
- clause/read_status_2401 · [test/tb/hbf_csr/test_route.py::severe](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/read_status
- clause/read_status_2408 · [test/tb/hbf/test_hbf_read.py::unfinished_writes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_status

**KV260** · K26-SLICE0 · [Component · physical log](../../runs/2026-12-31-slice0/fpga/board.log) · After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. Still open · This is the directory status. Check all final host response codes and data in the channel. · [Timing](../../runs/2026-12-31-slice0/fpga/timing.rpt)

**KV260** · K26-SLICEQ · [Component · physical log](../../runs/2026-12-31-sliceq/fpga/board.log) · After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. Still open · This is the directory status. Check all final host response codes and data in the channel. · [Timing](../../runs/2026-12-31-sliceq/fpga/timing.rpt)

**KV260** · K26-PICK0 · [Component · physical log](../../runs/2026-12-31-pick0/fpga/board.log) · After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. Still open · This is the directory status. Check all final host response codes and data in the channel. · [Timing](../../runs/2026-12-31-pick0/fpga/timing.rpt)

**KV260** · K26-CAPQ · [Component · physical log](../../runs/2026-12-31-capq/fpga/board.log) · After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. Still open · This is the directory status. Check all final host response codes and data in the channel. · [Timing](../../runs/2026-12-31-capq/fpga/timing.rpt)

**KV260** · K26-TAGQ · [Component · physical log](../../runs/2026-12-31-tagq/fpga/board.log) · After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. Still open · This is the directory status. Check all final host response codes and data in the channel. · [Timing](../../runs/2026-12-31-tagq/fpga/timing.rpt)

**KV260** · K26-DUOQ · [Component · physical log](../../runs/2026-12-31-duoq/fpga/board.log) · After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. Still open · This is the directory status. Check all final host response codes and data in the channel. · [Timing](../../runs/2026-12-31-duoq/fpga/timing.rpt)

**KV260** · K26-TILEQ · [Component · physical log](../../runs/2026-12-31-tileq/fpga/board.log) · After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. Still open · This is the directory status. Check all final host response codes and data in the channel. · [Timing](../../runs/2026-12-31-tileq/fpga/timing.rpt)

**KV260** · K26-TILE · [Component · physical log](../../runs/2026-12-31-tile/fpga/board.log) · After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. Still open · This is the directory status. Check all final host response codes and data in the channel. · [Timing](../../runs/2026-12-31-tile/fpga/timing.rpt)

**KV260** · K26-DIRECT · [Component · physical log](../../runs/2026-12-31-direct/fpga/board.log) · After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. Still open · This is the directory status. Check all final host response codes and data in the channel. · [Timing](../../runs/2026-12-31-direct/fpga/timing.rpt)

**KV260** · K26-RESET · [Component · physical log](../../runs/2026-12-31-reset/fpga/board.log) · After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. Still open · This is the directory status. Check all final host response codes and data in the channel. · [Timing](../../runs/2026-12-31-reset/fpga/timing.rpt)

**KV260** · K26-STRESS · [Component · physical log](../../runs/2026-12-30-cloud/fpga/board.log) · After retry the directory returned the incremented level and zero error fields in g2_info on 32,768 reads. Still open · This is the directory status. Check all final host response codes and data in the channel. · [Timing](../../runs/2026-12-30-cloud/fpga/timing.rpt)

**KV260** · K26-RETRY · [Component · physical log](../../runs/2026-12-29-retry/fpga/board.log) · Checked the plane's decision for 16 modeled outcomes. Still open · Check host-visible status encoding, payload and error routing. · [Timing](../../runs/2026-12-29-retry/fpga/timing.rpt)

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

- [PNR-hbf_rd_port](../trace/PNR-hbf_rd_port.md) · accepted · [Historical accepted · hbf_rd_port_asap7_900_PL_LG7XD3_cg_hard_p3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L54)

Design mapping

- `rtl/hbf/hbf_blk_look.sv` → hbf_blk (enclosing)
- `rtl/hbf/hbf_rd_port.sv` → hbf_rd_port (block)
- `rtl/hbf/hbf_therm.sv` → hbf_mgt (enclosing)
