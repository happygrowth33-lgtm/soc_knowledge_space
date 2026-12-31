# Tagged ECC pipeline

[All plans](index.md) · [MA-READ-ECC in the dashboard](../../index.html#ma/MA-READ-ECC) · Draft · Revision `2e44beb4bdb4`

## Micro Architecture Planning

**Interface** · Read plane, BCH decoder and R channel

Carry the tag with each 576-cell codeword. Return 512 payload bits with correction count, erased indication and uncorrectable status.

**Control, limits and open checks** · Target one codeword per cycle. Verify tag latency, correction threshold, erased data and residual failure rate independently.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/ecc.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-nand-N28

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-nand-N28](../trace/IP-nand-N28.md) → **MA-READ-ECC** · primary · SS-READ-ECC

[nand/N28 · Find the limit of error correction](../sdd/NAND.md#ip-nand-n28)

Inject faults below, at and above the correction limit and check both the data and the reported result.

Other plans · [MA-MEDIA](MA-MEDIA.md)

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

### IP-nand-N31

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-nand-N31](../trace/IP-nand-N31.md) → **MA-READ-ECC** · primary · SS-READ-ECC

[nand/N31 · Warn when a read needs substantial correction](../sdd/NAND.md#ip-nand-n31)

Return valid corrected data and raise the configured warning when the correction threshold is reached.

**RTL Implementation** · full · [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21) · [rtl/hbf/hbf_rd_port.sv L168](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L168)

**Verification** · [V-nand-N31](../trace/V-nand-N31.md) · pass · 1/1 criteria passed · 2 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N31)

- clause/ecc_2352 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/ecc

**PnR** · Physical scope for this IP

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

- [PNR-hbf_ecc_dec](../trace/PNR-hbf_ecc_dec.md) · accepted · [Historical accepted · hbf_ecc_dec_asap7_900_TAG_W7_cg_hard_d2](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L56)

Design mapping

- `rtl/hbf/hbf_ecc_dec.sv` → hbf_ecc_dec (block)
- `rtl/hbf/hbf_rd_port.sv` → hbf_rd_port (block)

### IP-nand-N33

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-nand-N33](../trace/IP-nand-N33.md) → **MA-READ-ECC** · shared · SS-READ-ECC

[nand/N33 · Measure errors that remain after correction](../sdd/NAND.md#ip-nand-n33)

Report the observed error rate, sample size and confidence bound for the target workload.

Other plans · [MA-MEDIA](MA-MEDIA.md)

**RTL Implementation** · unknown · [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21)

**Verification** · [V-nand-N33](../trace/V-nand-N33.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N33)

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

### IP-hbf-ecc

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-hbf-ecc](../trace/IP-hbf-ecc.md) → **MA-READ-ECC** · primary · SS-READ-ECC

[need/ecc · Correct recoverable errors and report lost data](../sdd/HBF.md#ip-hbf-ecc)

Return the original data within the correction limit. Report an uncorrectable read reliably and back the residual error target with measurements.

**RTL Implementation** · full · [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21) · [rtl/hbf_ecc/bch_enc.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf_ecc/bch_enc.sv#L1)

**Verification** · [V-hbf-ecc](../trace/V-hbf-ecc.md) · blocked · 6/8 criteria passed · 11 evidence records · [Revalidation · required](../../sdd.html#need/ecc)

- clause/ecc_2341 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/ecc
- clause/ecc_2352 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/ecc
- clause/ecc_2387 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/ecc
- clause/ecc_695 · [test/tb/hbf/test_hbf_read.py::mixed](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/ecc
- clause/ecc_695_2 · [test/tb/hbf_wr/test_hbf_wr.py::storm_plain](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml) · pass · evaluated under need/ecc
- clause/ecc_696 · [test/tb/hbf/test_hbf_read.py::codes](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json) · pass · evaluated under need/ecc

**PnR** · Physical scope for this IP

- [PNR-hbf_dat](../trace/PNR-hbf_dat.md) · clock tree · [Historical clock tree · hbf_dat_asap7_1000_cg_v4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L42) · The write plane now handles ownership and preemption differently.

- [PNR-hbf_ecc_dec](../trace/PNR-hbf_ecc_dec.md) · accepted · [Historical accepted · hbf_ecc_dec_asap7_900_TAG_W7_cg_hard_d2](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L56)

Design mapping

- `rtl/hbf/hbf_ecc_dec.sv` → hbf_ecc_dec (block)

### IP-hbf-read_status

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-READ](../trace/SS-READ.md) → [IP-hbf-read_status](../trace/IP-hbf-read_status.md) → **MA-READ-ECC** · primary · SS-READ-ECC

[need/read_status · Tell the host when read data is safe to use](../sdd/HBF.md#ip-hbf-read_status)

Distinguish a corrected read from lost data, a blocked request or an invalid address. Moving a page during a retry must never turn a good read into a loss report.

Other plans · [MA-LOG](MA-LOG.md)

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
