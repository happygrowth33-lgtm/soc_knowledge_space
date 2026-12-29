# Media reliability envelope

[All plans](index.md) · [MA-MEDIA in the dashboard](../../index.html#ma/MA-MEDIA) · Draft · Revision `c887ca55cbb7`

## Micro Architecture Planning

**Interface** · Array characterization and ECC

Feed measured raw-error distributions into the correction study. Separate wear, temperature, retention and read disturb.

**Control, limits and open checks** · Require residual-error and recovery-time bounds for each operating point before choosing a media limit.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/ecc.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-nand-N28

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-nand-N28](../trace/IP-nand-N28.md) → **MA-MEDIA** · shared · SS-MEDIA

[nand/N28 · Find the limit of error correction](../sdd/NAND.md#ip-nand-n28)

Inject faults below, at and above the correction limit and check both the data and the reported result.

Other plans · [MA-READ-ECC](MA-READ-ECC.md)

**RTL Implementation** · full · [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21) · [rtl/hbf/hbf_rd_port.sv L168](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L168)

**Verification** · [V-nand-N28](../trace/V-nand-N28.md) · pass · 2/2 criteria passed · 4 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N28)

- clause/ecc_2341 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/ecc
- clause/ecc_695 · [test/tb/hbf/test_hbf_read.py::mixed](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/ecc

**PnR** · Physical scope for this IP

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

- [PNR-hbf_ecc_dec](../trace/PNR-hbf_ecc_dec.md) · accepted · [Historical accepted · hbf_ecc_dec_asap7_900_TAG_W7_cg_hard_d2](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L56)

Design mapping

- `rtl/hbf/hbf_ecc_dec.sv` → hbf_ecc_dec (block)
- `rtl/hbf/hbf_rd_port.sv` → hbf_rd_port (block)

### IP-nand-N32

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-nand-N32](../trace/IP-nand-N32.md) → **MA-MEDIA** · primary · SS-MEDIA

[nand/N32 · Measure how wear and heat affect cell errors](../sdd/NAND.md#ip-nand-n32)

Collect raw error distributions across temperature, retention time and erase cycles using real media.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-nand-N32](../trace/V-nand-N32.md) · gap · 0/2 criteria passed · 2 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N32)

- nand.moved_levels · [moved_levels](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N32
- nand.raw_errors · [raw_errors](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N32

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

### IP-nand-N33

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-nand-N33](../trace/IP-nand-N33.md) → **MA-MEDIA** · primary · SS-MEDIA

[nand/N33 · Measure errors that remain after correction](../sdd/NAND.md#ip-nand-n33)

Report the observed error rate, sample size and confidence bound for the target workload.

Other plans · [MA-READ-ECC](MA-READ-ECC.md)

**RTL Implementation** · unknown · [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21)

**Verification** · [V-nand-N33](../trace/V-nand-N33.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N33)

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

### IP-nand-N40

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N40](../trace/IP-nand-N40.md) → **MA-MEDIA** · primary · SS-MEDIA

[nand/N40 · Retain data at high temperature](../sdd/NAND.md#ip-nand-n40)

Measure retention on powered devices at the specified temperature and wear level.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-nand-N40](../trace/V-nand-N40.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N40)

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

### IP-nand-N41

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N41](../trace/IP-nand-N41.md) → **MA-MEDIA** · primary · SS-MEDIA

[nand/N41 · Publish the retention limit after power loss](../sdd/NAND.md#ip-nand-n41)

Document the tested storage time and temperature the device can tolerate without power.

**RTL Implementation** · partial · [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448)

**Verification** · [V-nand-N41](../trace/V-nand-N41.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N41)

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-nand-N43

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N43](../trace/IP-nand-N43.md) → **MA-MEDIA** · primary · SS-MEDIA

[nand/N43 · Allow enough time to recover from read disturb](../sdd/NAND.md#ip-nand-n43)

Keep a safety margin between the warning threshold and the measured disturbance limit.

**RTL Implementation** · partial · [rtl/hbf/hbf_blk_rdc.sv L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L79) · [rtl/hbf/hbf_csr_regs.sv L229](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L229)

**Verification** · [V-nand-N43](../trace/V-nand-N43.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N43)

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

Design mapping

- `rtl/hbf/hbf_blk_rdc.sv` → hbf_blk (enclosing)
- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)

### IP-nand-N44

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-nand-N44](../trace/IP-nand-N44.md) → **MA-MEDIA** · primary · SS-MEDIA

[nand/N44 · Protect adjacent cells during programming](../sdd/NAND.md#ip-nand-n44)

Check neighboring pages after a write, a failed program and an interrupted program.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-nand-N44](../trace/V-nand-N44.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N44)

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate
