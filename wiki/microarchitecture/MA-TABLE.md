# Persistent boot map

[All plans](index.md) · [MA-TABLE in the dashboard](../../index.html#ma/MA-TABLE) · Draft · Revision `080cd4c6dcc3`

## Micro Architecture Planning

**Interface** · Boot reader, metadata writer and map RAM

Validate geometry, generation and commit markers before selecting a metadata copy. Fall back to factory marks when needed.

**Control, limits and open checks** · Interrupt the final write, wrap the generation counter and retry a failed read. Reject torn or foreign copies.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/planes.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-nand-N11

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N11](../trace/IP-nand-N11.md) → **MA-TABLE** · primary · SS-TABLE

[nand/N11 · Build the first map from factory bad-block marks](../sdd/NAND.md#ip-nand-n11)

Read factory marks and confirm that the initial mapping never assigns a defective block.

**RTL Implementation** · full · [rtl/hbf/hbf_boot.sv L740](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L740) · [rtl/hbf/hbf_boot.sv L747](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L747)

**Verification** · [V-nand-N11](../trace/V-nand-N11.md) · pass · 1/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N11)

- boot.first_start · [first_start](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N11

**PnR** · Physical scope for this IP

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · accepted · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-nand-N12

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N12](../trace/IP-nand-N12.md) → **MA-TABLE** · primary · SS-TABLE

[nand/N12 · Tell a clean shutdown from a power failure](../sdd/NAND.md#ip-nand-n12)

Use the saved metadata to choose the correct recovery path when power returns.

**RTL Implementation** · full · [rtl/hbf/hbf_boot.sv L376](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L376) · [rtl/hbf/hbf_boot.sv L656](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L656)

**Verification** · [V-nand-N12](../trace/V-nand-N12.md) · pass · 1/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N12)

- boot.service · [service](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N12

**PnR** · Physical scope for this IP

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · accepted · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-nand-N13

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N13](../trace/IP-nand-N13.md) → **MA-TABLE** · primary · SS-TABLE

[nand/N13 · Keep a valid mapping across a warm reset](../sdd/NAND.md#ip-nand-n13)

Reuse the retained table only when it still passes the integrity and configuration checks.

**RTL Implementation** · full · [rtl/hbf/hbf_boot.sv L429](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L429) · [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448)

**Verification** · [V-nand-N13](../trace/V-nand-N13.md) · pass · 1/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N13)

- boot.warm · [warm](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N13

**PnR** · Physical scope for this IP

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · accepted · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-nand-N14

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N14](../trace/IP-nand-N14.md) → **MA-TABLE** · primary · SS-TABLE

[nand/N14 · Reject a map saved for another device layout](../sdd/NAND.md#ip-nand-n14)

Change the geometry and confirm the boot path refuses the incompatible table.

**RTL Implementation** · full · [rtl/hbf/hbf_boot.sv L694](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L694) · [rtl/hbf/hbf_boot.sv L808](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L808)

**Verification** · [V-nand-N14](../trace/V-nand-N14.md) · pass · 1/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N14)

- boot.foreign · [foreign](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N14

**PnR** · Physical scope for this IP

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · accepted · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-nand-N15

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N15](../trace/IP-nand-N15.md) → **MA-TABLE** · primary · SS-TABLE

[nand/N15 · Ignore an incomplete shutdown record](../sdd/NAND.md#ip-nand-n15)

Interrupt the save at each step. On restart, use only a complete, valid copy.

**RTL Implementation** · full · [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448) · [rtl/hbf/hbf_boot.sv L599](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L599)

**Verification** · [V-nand-N15](../trace/V-nand-N15.md) · pass · 1/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N15)

- boot.half_a_stop · [half_a_stop](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N15

**PnR** · Physical scope for this IP

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · accepted · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-nand-N16

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N16](../trace/IP-nand-N16.md) → **MA-TABLE** · primary · SS-TABLE

[nand/N16 · Handle a failed metadata write during boot](../sdd/NAND.md#ip-nand-n16)

Isolate the failed block and protect the last usable copy of the mapping.

**RTL Implementation** · full · [rtl/hbf/hbf_boot.sv L560](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L560) · [rtl/hbf/hbf_boot.sv L584](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L584)

**Verification** · [V-nand-N16](../trace/V-nand-N16.md) · pass · 1/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N16)

- boot.program_fails · [program_fails](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N16

**PnR** · Physical scope for this IP

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · accepted · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-nand-N17

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N17](../trace/IP-nand-N17.md) → **MA-TABLE** · primary · SS-TABLE

[nand/N17 · Retry a failed read of the boot table](../sdd/NAND.md#ip-nand-n17)

Try the allowed read levels in sequence and report failure when no valid copy can be recovered.

**RTL Implementation** · full · [rtl/hbf/hbf_boot.sv L298](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L298) · [rtl/hbf/hbf_boot.sv L446](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L446)

**Verification** · [V-nand-N17](../trace/V-nand-N17.md) · pass · 1/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N17)

- boot.levels · [levels](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N17

**PnR** · Physical scope for this IP

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · accepted · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-nand-N18

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-nand-N18](../trace/IP-nand-N18.md) → **MA-TABLE** · primary · SS-TABLE

[nand/N18 · Choose the newest valid copy after a counter wraps](../sdd/NAND.md#ip-nand-n18)

Compare generations across rollover and reject ambiguous or incomplete copies.

**RTL Implementation** · partial · [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448) · [rtl/hbf/hbf_boot.sv L724](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L724)

**Verification** · [V-nand-N18](../trace/V-nand-N18.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N18)

**PnR** · Physical scope for this IP

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · accepted · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-nand-N24

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-MEDIA](../trace/SS-MEDIA.md) → [IP-nand-N24](../trace/IP-nand-N24.md) → **MA-TABLE** · shared · SS-TABLE

[nand/N24 · Recover after power fails during a write or erase](../sdd/NAND.md#ip-nand-n24)

Cut power at several points in the operation. On restart, reject incomplete data and preserve unrelated blocks.

Other plans · [MA-ER-AUTO](MA-ER-AUTO.md) · [MA-WR-PROG](MA-WR-PROG.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_boot.sv L448](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L448)

**Verification** · [V-nand-N24](../trace/V-nand-N24.md) · gap · 0/3 criteria passed · 3 evidence records · [Revalidation · unchanged](../../sdd.html#nand/N24)

- full.power_cut · [power_cut](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N24
- wrong69.misuse_3 · [misuse_3](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N24
- wrong69.misuse_4 · [misuse_4](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json) · pass · evaluated under nand/N24

**PnR** · Physical scope for this IP

- [PNR-media](../trace/PNR-media.md) · separate

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-hbf-stop

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-hbf-stop](../trace/IP-hbf-stop.md) → **MA-TABLE** · primary · SS-TABLE

[need/stop · Save the mapping before shutdown](../sdd/HBF.md#ip-hbf-stop)

Stop accepting work, finish pending operations and save the mapping. Verify the shutdown status and recovered data at the next boot.

**RTL Implementation** · full · [rtl/hbf/hbf_boot.sv L632](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L632) · [rtl/hbf/hbf_boot.sv L788](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L788)

**Verification** · [V-hbf-stop](../trace/V-hbf-stop.md) · gap · 3/8 criteria passed · 4 evidence records · [Revalidation · unchanged](../../sdd.html#need/stop)

- clause/stop_3074 · [test/tb/hbf_csr/test_route.py::not_ready](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/stop
- clause/stop_3074 · [test/tb/hbf_csr/test_route.py::on_and_off](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/stop
- clause/stop_3088 · [test/tb/hbf_csr/test_regs.py::state_of_the_hardware](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/stop
- clause/stop_3094 · [test/tb/hbf_csr/test_regs.py::state_of_the_hardware](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/stop

**PnR** · Physical scope for this IP

- [PNR-hbf_boot](../trace/PNR-hbf_boot.md) · accepted · [Historical accepted · hbf_boot_asap7_900_cg_hard](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L45)

Design mapping

- `rtl/hbf/hbf_boot.sv` → hbf_boot (block)

### IP-tsv-T16

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T16](../trace/IP-tsv-T16.md) → **MA-TABLE** · shared · SS-TABLE

[tsv/T16 · Read the repair map even when a path has failed](../sdd/TSV.md#ip-tsv-t16)

Check that the device can reach the map before it has applied the repairs described in that map.

Other plans · [MA-TSV-REPAIR](MA-TSV-REPAIR.md)

**RTL Implementation** · unknown · [rtl/hbf/hbf_boot.sv L393](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L393)

**Verification** · [V-tsv-T16](../trace/V-tsv-T16.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T16)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate
