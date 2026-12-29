# Vertical wire diagnostics

[All plans](index.md) · [MA-TSV-DIAG in the dashboard](../../index.html#ma/MA-TSV-DIAG) · Draft · Revision `dfad245b0e7d`

## Micro Architecture Planning

**Interface** · BIST patterns and die loopback

Drive complementary and neighbor patterns. Compare per-die loopback values to localize failing bit positions.

**Control, limits and open checks** · Repeat intermittent, open, stuck and short cases. Confirm diagnostics remain reachable after a control fault.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_test.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-tsv

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-hbf-tsv](../trace/IP-hbf-tsv.md) → **MA-TSV-DIAG** · primary · SS-TSV-DIAG

[need/tsv · Detect and repair failed vertical connections](../sdd/HBF.md#ip-hbf-tsv)

Find open or shorted connections, switch both ends to the assigned spare and report any fault that cannot be repaired.

Other plans · [MA-TSV-REPAIR](MA-TSV-REPAIR.md)

**RTL Implementation** · deferred · No reviewed RTL location

**Verification** · [V-hbf-tsv](../trace/V-hbf-tsv.md) · deferred · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#need/tsv)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T04

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T04](../trace/IP-tsv-T04.md) → **MA-TSV-DIAG** · primary · SS-TSV-DIAG

[tsv/T04 · Locate a failed vertical wire](../sdd/TSV.md#ip-tsv-t04)

Inject a fault between the base and core dies. The reported position must match the injected wire.

**RTL Implementation** · absent · [rtl/hbf/hbf_die_chain.sv L102](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L102) · [rtl/hbf/hbf_die_pins.sv L61](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L61)

**Verification** · [V-tsv-T04](../trace/V-tsv-T04.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T04)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T05

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T05](../trace/IP-tsv-T05.md) → **MA-TSV-DIAG** · primary · SS-TSV-DIAG

[tsv/T05 · Detect open and stuck wires](../sdd/TSV.md#ip-tsv-t05)

Exercise both signal values on every path and verify that the diagnostic identifies opens and stuck signals.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-tsv-T05](../trace/V-tsv-T05.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T05)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T06

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T06](../trace/IP-tsv-T06.md) → **MA-TSV-DIAG** · primary · SS-TSV-DIAG

[tsv/T06 · Detect shorts between neighboring wires](../sdd/TSV.md#ip-tsv-t06)

Drive adjacent wires in opposite directions and check that the diagnostic identifies the affected pair.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-tsv-T06](../trace/V-tsv-T06.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T06)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T07

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T07](../trace/IP-tsv-T07.md) → **MA-TSV-DIAG** · primary · SS-TSV-DIAG

[tsv/T07 · Catch faults that appear intermittently](../sdd/TSV.md#ip-tsv-t07)

Vary the fault duration and frequency and measure the smallest event the test can detect.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-tsv-T07](../trace/V-tsv-T07.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T07)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T08

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T08](../trace/IP-tsv-T08.md) → **MA-TSV-DIAG** · primary · SS-TSV-DIAG

[tsv/T08 · Keep diagnostics available after a control fault](../sdd/TSV.md#ip-tsv-t08)

Break a diagnostic control wire and confirm that the redundant path still works.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-tsv-T08](../trace/V-tsv-T08.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T08)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T09

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T09](../trace/IP-tsv-T09.md) → **MA-TSV-DIAG** · primary · SS-TSV-DIAG

[tsv/T09 · Test each core die with a loopback](../sdd/TSV.md#ip-tsv-t09)

Route a known pattern back from the selected die and verify the returned data and identity.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-tsv-T09](../trace/V-tsv-T09.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T09)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T22

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T22](../trace/IP-tsv-T22.md) → **MA-TSV-DIAG** · shared · SS-TSV-DIAG

[tsv/T22 · Keep diagnostic results consistent](../sdd/TSV.md#ip-tsv-t22)

Repeat the same fault at boot, through a management command and through self-repair. Compare the reported locations.

Other plans · [MA-TSV-ADMIN](MA-TSV-ADMIN.md) · [MA-BIST](MA-BIST.md)

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-tsv-T22](../trace/V-tsv-T22.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T22)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate
