# Wear and refresh policy

[All plans](index.md) · [MA-WEAR in the dashboard](../../index.html#ma/MA-WEAR) · Draft · Revision `6eed76e9e25e`

## Micro Architecture Planning

**Interface** · Read counters, erase counts and zone map

Use per-block history to schedule refresh and wear balancing. Publish capacity and lifetime warnings to firmware.

**Control, limits and open checks** · Change thresholds during a refresh and interrupt a zone exchange. Check both data identity and counters.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/planes.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-nand-N37

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N37](../trace/IP-nand-N37.md) → **MA-WEAR** · primary · SS-WEAR

[nand/N37 · Change the wear-leveling policy safely](../sdd/NAND.md#ip-nand-n37)

Switch modes while the device is active. Check that only permitted moves occur and data remains intact.

**RTL Implementation** · full · [rtl/hbf/hbf_blk_eng.sv L876](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L876) · [rtl/hbf/hbf_blk_eng.sv L955](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L955)

**Verification** · [V-nand-N37](../trace/V-nand-N37.md) · pass · 3/3 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N37)

- clause/wear_3067 · [test/tb/hbf_csr/test_regs.py::every_bit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/wear
- clause/wear_3067 · [test/tb/hbf_csr/test_regs.py::features](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/wear
- clause/wear_3069 · [test/tb/hbf_blk/test_hbf_blk.py::random_traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/wear
- clause/wear_3071 · [test/tb/hbf_blk/test_hbf_blk.py::host_levels](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/wear

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)

### IP-nand-N38

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N38](../trace/IP-nand-N38.md) → **MA-WEAR** · primary · SS-WEAR

[nand/N38 · Report erase counts and lifetime limits](../sdd/NAND.md#ip-nand-n38)

Compare the current, average and maximum program/erase counts against the reference counters.

**RTL Implementation** · full · [rtl/hbf/hbf_csr_regs.sv L280](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L280) · [rtl/hbf/hbf_csr_regs.sv L281](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L281)

**Verification** · [V-nand-N38](../trace/V-nand-N38.md) · pass · 2/2 criteria passed · 6 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N38)

- clause/wear_3295 · [test/tb/hbf_csr/test_regs.py::after_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/wear
- clause/wear_3295 · [test/tb/hbf_csr/test_regs.py::every_bit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/wear
- clause/wear_3304 · [test/tb/hbf_blk/test_hbf_blk.py::random_traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/wear
- clause/wear_3304 · [test/tb/hbf_csr/test_regs.py::state_of_the_hardware](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/wear

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)

### IP-nand-N39

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N39](../trace/IP-nand-N39.md) → **MA-WEAR** · primary · SS-WEAR

[nand/N39 · Refresh a block before repeated reads damage it](../sdd/NAND.md#ip-nand-n39)

Track reads per physical block and verify that a refresh starts before the safe limit.

**RTL Implementation** · full · [rtl/hbf/hbf_blk_rdc.sv L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L79) · [rtl/hbf/hbf_blk_rdc.sv L82](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L82)

**Verification** · [V-nand-N39](../trace/V-nand-N39.md) · pass · 4/4 criteria passed · 11 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N39)

- clause/read_count_5004 · [test/tb/hbf_blk/test_hbf_blk.py::counters](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/read_count
- clause/read_count_5004 · [test/tb/hbf_blk/test_hbf_blk.py::random_traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/read_count
- clause/read_count_5006 · [test/tb/hbf_csr/test_regs.py::blocks_and_zones](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/read_count
- clause/read_count_5007 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_count
- clause/read_count_5007 · [test/tb/hbf_blk/test_hbf_blk.py::counters](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/read_count
- clause/read_count_702_2 · [test/tb/hbf/test_hbf_read.py::mixed](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_count
- clause/read_count_702_2 · [test/tb/hbf_blk/test_hbf_blk.py::counters](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/read_count

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_blk_rdc.sv` → hbf_blk (enclosing)

### IP-nand-N42

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N42](../trace/IP-nand-N42.md) → **MA-WEAR** · primary · SS-WEAR

[nand/N42 · Notify the host as the device wears out](../sdd/NAND.md#ip-nand-n42)

Verify the life estimate and warnings near the endurance limit and document the end-of-life policy.

**RTL Implementation** · partial · [rtl/hbf/hbf_csr_regs.sv L280](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L280) · [rtl/hbf/hbf_csr_regs.sv L281](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L281)

**Verification** · [V-nand-N42](../trace/V-nand-N42.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N42)

**PnR** · Physical scope for this IP

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

- [PNR-system](../trace/PNR-system.md) · separate

Design mapping

- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)

### IP-hbf-read_count

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-hbf-read_count](../trace/IP-hbf-read_count.md) → **MA-WEAR** · primary · SS-WEAR

[need/read_count · Warn when a block exceeds its read limit](../sdd/HBF.md#ip-hbf-read_count)

Count physical reads, check the warning threshold and verify how each counter changes after a refresh.

**RTL Implementation** · full · [rtl/hbf/hbf_blk_rdc.sv L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L79) · [rtl/hbf/hbf_blk_rdc.sv L82](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L82) · [rtl/hbf/hbf_csr_regs.sv L229](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L229)

**Verification** · [V-hbf-read_count](../trace/V-hbf-read_count.md) · pass · 6/6 criteria passed · 15 evidence records · [Revalidation · unchanged](../../sdd.html#need/read_count)

- clause/read_count_5004 · [test/tb/hbf_blk/test_hbf_blk.py::counters](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/read_count
- clause/read_count_5004 · [test/tb/hbf_blk/test_hbf_blk.py::random_traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/read_count
- clause/read_count_5006 · [test/tb/hbf_csr/test_regs.py::blocks_and_zones](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/read_count
- clause/read_count_5006_2 · [test/tb/hbf_blk/test_hbf_blk.py::limit_lowered](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/read_count
- clause/read_count_5007 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_count
- clause/read_count_5007 · [test/tb/hbf_blk/test_hbf_blk.py::counters](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/read_count
- clause/read_count_702 · [test/tb/hbf_blk/test_hbf_blk.py::resets](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/read_count
- clause/read_count_702_2 · [test/tb/hbf/test_hbf_read.py::mixed](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/read_count
- clause/read_count_702_2 · [test/tb/hbf_blk/test_hbf_blk.py::counters](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/read_count

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_blk_rdc.sv` → hbf_blk (enclosing)
- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)

### IP-hbf-refresh

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-hbf-refresh](../trace/IP-hbf-refresh.md) → **MA-WEAR** · primary · SS-WEAR

[need/refresh · Refresh data before it becomes unreliable](../sdd/HBF.md#ip-hbf-refresh)

Trigger a rewrite at the read or retention limit. Verify data, counters and concurrent reads while the mapping changes.

**RTL Implementation** · full · [rtl/hbf/hbf_blk_eng.sv L876](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L876) · [rtl/hbf/hbf_blk_rdc.sv L82](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L82) · [rtl/hbf/hbf_wr_pln.sv L234](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L234)

**Verification** · [V-hbf-refresh](../trace/V-hbf-refresh.md) · gap · 1/5 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#need/refresh)

- clause/refresh_5004 · [test/tb/hbf_blk/test_hbf_blk.py::counters](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/refresh

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)
- `rtl/hbf/hbf_blk_rdc.sv` → hbf_blk (enclosing)
- `rtl/hbf/hbf_wr_pln.sv` → hbf_dat (enclosing)

### IP-hbf-wear

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-hbf-wear](../trace/IP-hbf-wear.md) → **MA-WEAR** · primary · SS-WEAR

[need/wear · Spread erase cycles across blocks](../sdd/HBF.md#ip-hbf-wear)

Check automatic, host-managed and disabled wear leveling. Every valid address must still return the same data after a move.

**RTL Implementation** · full · [rtl/hbf/hbf_blk_eng.sv L876](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L876) · [rtl/hbf/hbf_blk_eng.sv L1201](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1201)

**Verification** · [V-hbf-wear](../trace/V-hbf-wear.md) · gap · 6/7 criteria passed · 13 evidence records · [Revalidation · unchanged](../../sdd.html#need/wear)

- clause/wear_3067 · [test/tb/hbf_csr/test_regs.py::every_bit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/wear
- clause/wear_3067 · [test/tb/hbf_csr/test_regs.py::features](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/wear
- clause/wear_3069 · [test/tb/hbf_blk/test_hbf_blk.py::random_traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/wear
- clause/wear_3071 · [test/tb/hbf_blk/test_hbf_blk.py::host_levels](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/wear
- clause/wear_3295 · [test/tb/hbf_csr/test_regs.py::after_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/wear
- clause/wear_3295 · [test/tb/hbf_csr/test_regs.py::every_bit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/wear
- clause/wear_3304 · [test/tb/hbf_blk/test_hbf_blk.py::random_traffic](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/wear
- clause/wear_3304 · [test/tb/hbf_csr/test_regs.py::state_of_the_hardware](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/wear
- clause/wear_4958 · [test/tb/hbf_wr/test_hbf_wr.py::storm_plain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/wear

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)

### IP-hbf-zones

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-hbf-zones](../trace/IP-hbf-zones.md) → **MA-WEAR** · primary · SS-WEAR

[need/zones · Swap zones without mixing up their data](../sdd/HBF.md#ip-hbf-zones)

Check addresses, data and erase counts after a swap. Reject an invalid swap without changing either zone.

**RTL Implementation** · full · [rtl/hbf/hbf_blk_eng.sv L1115](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1115) · [rtl/hbf/hbf_csr.sv L376](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L376)

**Verification** · [V-hbf-zones](../trace/V-hbf-zones.md) · pass · 8/8 criteria passed · 10 evidence records · [Revalidation · unchanged](../../sdd.html#need/zones)

- clause/zones_1764 · [test/tb/hbf_csr/test_cmd.py::remap](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/zones
- clause/zones_1766 · [test/tb/hbf_blk/test_hbf_blk.py::jobs](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/zones
- clause/zones_1811 · [test/tb/hbf_csr/test_cmd.py::remap](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/zones
- clause/zones_1835 · [test/tb/hbf_csr/test_cmd.py::remap](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/zones
- clause/zones_1837 · [test/tb/hbf_csr/test_cmd.py::random_commands](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/zones
- clause/zones_1837 · [test/tb/hbf_csr/test_cmd.py::remap](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/zones
- clause/zones_4964 · [test/tb/hbf_blk/test_hbf_blk.py::jobs](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/zones
- clause/zones_4964 · [test/tb/hbf_csr/test_regs.py::after_reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/zones
- clause/zones_4965 · [test/tb/hbf_csr/test_regs.py::blocks_and_zones](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/zones
- clause/zones_4969 · [test/tb/hbf_csr/test_cmd.py::exchange_waits_for_reads](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/zones

**PnR** · Physical scope for this IP

- [PNR-hbf_blk](../trace/PNR-hbf_blk.md) · accepted · [Historical accepted · hbf_blk_asap7_1000_cg_v3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L43)

- [PNR-hbf_mgt](../trace/PNR-hbf_mgt.md) · accepted · [Historical accepted · hbf_mgt_asap7_900_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L44)

Design mapping

- `rtl/hbf/hbf_blk_eng.sv` → hbf_blk (enclosing)
- `rtl/hbf/hbf_csr.sv` → hbf_mgt (enclosing)

### IP-npu-R21

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R21](../trace/IP-npu-R21.md) → **MA-WEAR** · shared · SS-WEAR

[npu/R21 · Run flash maintenance in the background](../sdd/NPU.md#ip-npu-r21)

Measure rewrite rates at full and thermally limited speeds while keeping the expert bandwidth loss at or below 1%.

Other plans · [MA-HOST](MA-HOST.md)

**RTL Implementation** · full · [rtl/soc/chan_dma.sv L192](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/chan_dma.sv#L192)

**Verification** · [V-npu-R21](../trace/V-npu-R21.md) · gap · 0/5 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R21)

**PnR** · Physical scope for this IP

- [PNR-software](../trace/PNR-software.md) · separate
