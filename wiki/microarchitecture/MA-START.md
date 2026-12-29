# Boot and reset sequencing

[All plans](index.md) · [MA-START in the dashboard](../../index.html#ma/MA-START) · Draft · Revision `277e281d12e1`

## Micro Architecture Planning

**Interface** · Channel initialization and NAND boot

Hold normal traffic until die initialization and mapping restore finish. Sequence channel readiness independently.

**Control, limits and open checks** · Interrupt startup at each boundary and compare external and software resets for data preservation.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_die.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-nand-N10

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N10](../trace/IP-nand-N10.md) → **MA-START** · primary · SS-START

[nand/N10 · Start each NAND die in the right order](../sdd/NAND.md#ip-nand-n10)

Check the reset and initialization sequence for every die before the first data access.

**RTL Implementation** · full · [rtl/hbf/hbf_boot.sv L390](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L390) · [rtl/hbf/hbf_boot.sv L393](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L393)

**Verification** · [V-nand-N10](../trace/V-nand-N10.md) · pass · 2/2 criteria passed · 2 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N10)

- boot.first_start · [first_start](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N10
- boot.reset_beside_a_command · [reset_beside_a_command](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N10

**PnR** · Physical scope for this IP

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · accepted · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-hbf-nand_init

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-hbf-nand_init](../trace/IP-hbf-nand_init.md) → **MA-START** · primary · SS-START

[need/nand_init · Prepare the flash before serving requests](../sdd/HBF.md#ip-hbf-nand_init)

Initialize the core dies and rebuild the required mapping state. Keep user traffic out until the channel is ready.

**RTL Implementation** · partial · [rtl/hbf/hbf_boot.sv L410](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L410) · [rtl/hbf/hbf_boot.sv L614](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L614)

**Verification** · [V-hbf-nand_init](../trace/V-hbf-nand_init.md) · gap · 2/10 criteria passed · 2 evidence records · [Revalidation · unchanged](../../sdd.html#need/nand_init)

- clause/nand_init_3094 · [test/tb/hbf_csr/test_route.py::not_ready](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/nand_init
- clause/nand_init_3607 · [test/tb/hbf_die/test_rst.py::test_rst_heat](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/nand_init

**PnR** · Physical scope for this IP

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · accepted · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-hbf-power_up

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-hbf-power_up](../trace/IP-hbf-power_up.md) → **MA-START** · primary · SS-START

[need/power_up · Bring each channel to Ready](../sdd/HBF.md#ip-hbf-power_up)

Apply power, clocks and resets in order. Hold traffic until the channel and link have both completed startup.

Other plans · [MA-LINK-STATE](MA-LINK-STATE.md) · [MA-RAILS](MA-RAILS.md)

**RTL Implementation** · full · [rtl/hbf/hbf_aon.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L160) · [rtl/hbf/hbf_boot.sv L614](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L614) · [rtl/hbf/hbf_rst.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L139)

**Verification** · [V-hbf-power_up](../trace/V-hbf-power_up.md) · blocked · 4/10 criteria passed · 10 evidence records · [Revalidation · required](../../sdd.html#need/power_up)

- clause/power_up_3494 · [test/tb/hbf_die/test_review_rst.py::test_review_100mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/power_up
- clause/power_up_3494 · [test/tb/hbf_die/test_rst.py::test_rst_pins](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/power_up
- clause/power_up_3607 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/power_up
- clause/power_up_3629 · [test/tb/hbf_die/test_review_rst.py::test_review_100mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/power_up
- clause/power_up_3629 · [test/tb/hbf_die/test_review_rst.py::test_review_200mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/power_up
- clause/power_up_3629 · [test/tb/hbf_die/test_rst.py::test_rst_tables](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/power_up
- clause/power_up_983 · [test/tb/hbf_die/test_rst.py::test_rst_types](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/power_up

**PnR** · Physical scope for this IP

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · accepted · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

- [PNR-hbf_die_aon](../trace/PNR-hbf_die_aon.md) · accepted · [Historical accepted · hbf_die_aon_asap7_5000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L67)

Design mapping

- `rtl/hbf/hbf_aon.sv` → hbf_die_aon (enclosing)
- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-hbf-resets

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-hbf-resets](../trace/IP-hbf-resets.md) → **MA-START** · primary · SS-START

[need/resets · Protect data across external resets](../sdd/HBF.md#ip-hbf-resets)

Exercise each reset while requests are in flight. Preserve persistent data and keep stale responses out of the next session.

Other plans · [MA-CLK](MA-CLK.md)

**RTL Implementation** · full · [rtl/hbf/hbf_rst.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L139) · [rtl/hbf/hbf_rst.sv L215](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L215)

**Verification** · [V-hbf-resets](../trace/V-hbf-resets.md) · gap · 6/7 criteria passed · 18 evidence records · [Revalidation · unchanged](../../sdd.html#need/resets)

- clause/resets_3509 · [test/tb/hbf_blk/test_hbf_blk.py::resets](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json) · pass · evaluated under need/resets
- clause/resets_3524 · [test/tb/hbf_die/test_rst.py::test_rst_pins](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3527 · [test/tb/hbf_die/test_rst.py::test_rst_marks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3527 · [test/tb/hbf_die/test_rst.py::test_rst_twice](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3530 · [test/tb/hbf_die/test_rst.py::test_rst_pins](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3769 · [test/tb/hbf_boot/test_hbf_therm.py::states](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json) · pass · evaluated under need/resets
- clause/resets_3769 · [test/tb/hbf_csr/test_regs.py::things_that_happen](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/resets
- clause/resets_3769 · [test/tb/hbf_die/test_review_rst.py::test_review_100mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3769 · [test/tb/hbf_die/test_review_rst.py::test_review_200mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3769 · [test/tb/hbf_die/test_rst.py::test_rst_clock](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3769 · [test/tb/hbf_die/test_rst.py::test_rst_marks](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_3769 · [test/tb/hbf_die/test_rst.py::test_rst_random](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets
- clause/resets_771 · [test/tb/hbf_die/test_rst.py::test_rst_pins](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/resets

**PnR** · Physical scope for this IP

- [PNR-hbf_die_aon](../trace/PNR-hbf_die_aon.md) · accepted · [Historical accepted · hbf_die_aon_asap7_5000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L67)

### IP-hbf-soft_reset

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-hbf-soft_reset](../trace/IP-hbf-soft_reset.md) → **MA-START** · primary · SS-START

[need/soft_reset · Restart a channel from firmware](../sdd/HBF.md#ip-hbf-soft_reset)

Exercise each supported BUCR reset. Check pending requests, retained data, link recovery and the first operation after restart.

**RTL Implementation** · full · [rtl/hbf/hbf_csr_regs.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L196) · [rtl/hbf/hbf_rst.sv L215](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L215)

**Verification** · [V-hbf-soft_reset](../trace/V-hbf-soft_reset.md) · blocked · 5/6 criteria passed · 10 evidence records · [Revalidation · required](../../sdd.html#need/soft_reset)

- clause/soft_reset_3112 · [test/tb/hbf_csr/test_cmd.py::reset_command](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/soft_reset
- clause/soft_reset_3112_2 · [test/tb/hbf_csr/test_cmd.py::reset_command](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/soft_reset
- clause/soft_reset_3112_2 · [test/tb/hbf_die/test_review_rst.py::test_review_100mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/soft_reset
- clause/soft_reset_3112_2 · [test/tb/hbf_die/test_review_rst.py::test_review_200mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/soft_reset
- clause/soft_reset_3112_2 · [test/tb/hbf_die/test_rst.py::test_rst_pairs](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/soft_reset
- clause/soft_reset_3112_2 · [test/tb/hbf_die/test_rst.py::test_rst_random](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/soft_reset
- clause/soft_reset_3112_3 · [test/tb/hbf_csr/test_cmd.py::reset_command](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/soft_reset
- clause/soft_reset_3115 · [test/tb/hbf_csr/test_cmd.py::reset_command](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/soft_reset
- clause/soft_reset_3115 · [test/tb/hbf_csr/test_regs.py::every_bit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/soft_reset
- clause/soft_reset_3118 · [test/tb/hbf_die/test_rst.py::test_rst_types](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/soft_reset

**PnR** · Physical scope for this IP

- [PNR-hbf_die_aon](../trace/PNR-hbf_die_aon.md) · accepted · [Historical accepted · hbf_die_aon_asap7_5000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L67)

Design mapping

- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)

### IP-tsv-T03

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T03](../trace/IP-tsv-T03.md) → **MA-START** · shared · SS-START

[tsv/T03 · Reset one path without disturbing another](../sdd/TSV.md#ip-tsv-t03)

Reset each interface independently and verify that unrelated planes keep their state.

Other plans · [MA-TSV-DATA](MA-TSV-DATA.md)

**RTL Implementation** · full · [rtl/hbf/hbf_die_chain.sv L94](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L94) · [rtl/hbf/hbf_die_chain.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L97) · [rtl/hbf/hbf_die_pins.sv L64](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L64)

**Verification** · [V-tsv-T03](../trace/V-tsv-T03.md) · pass · 1/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T03)

- vertical.reset · [reset](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under tsv/T03

**PnR** · Physical scope for this IP

- [PNR-hbf_cmd](../trace/PNR-hbf_cmd.md) · accepted · [Historical accepted · hbf_cmd_asap7_900_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L46)

- [PNR-hbf_die_pins](../trace/PNR-hbf_die_pins.md) · accepted · [Historical accepted · hbf_die_pins_asap7_1000_cg_hard_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L66)

- [PNR-package](../trace/PNR-package.md) · separate

Design mapping

- `rtl/hbf/hbf_die_pins.sv` → hbf_die_pins (block)

### IP-ucie-1064

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-ucie-1064](../trace/IP-ucie-1064.md) → **MA-START** · shared · SS-START

[ucie/1064 · Wait until both ends are ready](../sdd/UCIe.md#ip-ucie-1064)

Hold one partner in startup and send an early request. The link must neither accept it too soon nor leave it waiting forever.

Other plans · [MA-LINK-STATE](MA-LINK-STATE.md)

**RTL Implementation** · full · [rtl/link/hbf_link_cfg.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L132) · [rtl/ucie/ucie_adapter_lsm.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_lsm.sv#L196)

**Verification** · [V-ucie-1064](../trace/V-ucie-1064.md) · blocked · 0/1 criteria passed · 1 evidence records · [Revalidation · required](../../sdd.html#ucie/1064)

- clause/ucie_1064 · [starts](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json) · pass · evaluated under ucie/1064

**PnR** · Physical scope for this IP

- [PNR-hbf_link_dev](../trace/PNR-hbf_link_dev.md) · accepted · [Historical accepted · hbf_link_dev_asap7_1000_RX_W168_cg_d19_e1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L38)

- [PNR-ucie_adapter_wrap](../trace/PNR-ucie_adapter_wrap.md) · clock tree · [Historical clock tree · ucie_adapter_wrap_asap7_950_CNT_W32_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L37) · Repeat synthesis and routing after changes to the header and CRC input order.

Design mapping

- `rtl/ucie/ucie_adapter_lsm.sv` → ucie_adapter_wrap (enclosing)
