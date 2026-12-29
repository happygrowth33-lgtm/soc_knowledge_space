# Vertical spare selection

[All plans](index.md) · [MA-TSV-REPAIR in the dashboard](../../index.html#ma/MA-TSV-REPAIR) · Draft · Revision `88c88d2ceab6`

## Micro Architecture Planning

**Interface** · Spare muxes and persistent repair map

Assign distinct spares within each repair group and apply a consistent map at both ends before enabling traffic.

**Control, limits and open checks** · Test one spare per 32 signals as a candidate. Interrupt map writes, exhaust a group and check rerouted timing.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_die.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-tsv

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-hbf-tsv](../trace/IP-hbf-tsv.md) → **MA-TSV-REPAIR** · shared · SS-TSV-REPAIR

[need/tsv · Detect and repair failed vertical connections](../sdd/HBF.md#ip-hbf-tsv)

Find open or shorted connections, switch both ends to the assigned spare and report any fault that cannot be repaired.

Other plans · [MA-TSV-DIAG](MA-TSV-DIAG.md)

**RTL Implementation** · deferred · No reviewed RTL location

**Verification** · [V-hbf-tsv](../trace/V-hbf-tsv.md) · deferred · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#need/tsv)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T10

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T10](../trace/IP-tsv-T10.md) → **MA-TSV-REPAIR** · primary · SS-TSV-REPAIR

[tsv/T10 · Match each broken wire to a spare](../sdd/TSV.md#ip-tsv-t10)

Check that the repair table assigns no spare twice and reports unmapped faults.

**RTL Implementation** · absent · [rtl/hbf/hbf_die_chain.sv L102](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L102)

**Verification** · [V-tsv-T10](../trace/V-tsv-T10.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T10)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T11

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T11](../trace/IP-tsv-T11.md) → **MA-TSV-REPAIR** · primary · SS-TSV-REPAIR

[tsv/T11 · Evaluate one spare for every 32 signals](../sdd/TSV.md#ip-tsv-t11)

Test every single failure in each proposed group and record the cost of the extra wires.

Other plans · [MA-BOND](MA-BOND.md)

**RTL Implementation** · absent · [rtl/hbf/hbf_base_die.sv L88](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L88) · [rtl/hbf/hbf_base_die.sv L107](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L107)

**Verification** · [V-tsv-T11](../trace/V-tsv-T11.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T11)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T12

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T12](../trace/IP-tsv-T12.md) → **MA-TSV-REPAIR** · primary · SS-TSV-REPAIR

[tsv/T12 · Apply the same repair at both ends](../sdd/TSV.md#ip-tsv-t12)

Compare the shift mapping on both dies and repeat the data test after repair.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-tsv-T12](../trace/V-tsv-T12.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T12)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T13

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T13](../trace/IP-tsv-T13.md) → **MA-TSV-REPAIR** · primary · SS-TSV-REPAIR

[tsv/T13 · Stop safely when a group runs out of spares](../sdd/TSV.md#ip-tsv-t13)

Inject multiple faults into one repair group and check that the device reports the failure before using the damaged path.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-tsv-T13](../trace/V-tsv-T13.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T13)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T14

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T14](../trace/IP-tsv-T14.md) → **MA-TSV-REPAIR** · primary · SS-TSV-REPAIR

[tsv/T14 · Repair independent groups in parallel](../sdd/TSV.md#ip-tsv-t14)

Inject one fault in each of several groups and check that the repairs leave other groups unchanged.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-tsv-T14](../trace/V-tsv-T14.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T14)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T15

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T15](../trace/IP-tsv-T15.md) → **MA-TSV-REPAIR** · primary · SS-TSV-REPAIR

[tsv/T15 · Load the repair map before normal traffic](../sdd/TSV.md#ip-tsv-t15)

Power up with a known repair map and verify the first command uses the repaired lanes.

**RTL Implementation** · absent · [rtl/hbf/hbf_boot.sv L390](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L390)

**Verification** · [V-tsv-T15](../trace/V-tsv-T15.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T15)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T16

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T16](../trace/IP-tsv-T16.md) → **MA-TSV-REPAIR** · primary · SS-TSV-REPAIR

[tsv/T16 · Read the repair map even when a path has failed](../sdd/TSV.md#ip-tsv-t16)

Check that the device can reach the map before it has applied the repairs described in that map.

Other plans · [MA-TABLE](MA-TABLE.md)

**RTL Implementation** · unknown · [rtl/hbf/hbf_boot.sv L393](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L393)

**Verification** · [V-tsv-T16](../trace/V-tsv-T16.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T16)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T17

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T17](../trace/IP-tsv-T17.md) → **MA-TSV-REPAIR** · primary · SS-TSV-REPAIR

[tsv/T17 · Keep a valid repair map through an interrupted update](../sdd/TSV.md#ip-tsv-t17)

Cut power while saving the table. Recover a complete version on the next boot.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-tsv-T17](../trace/V-tsv-T17.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T17)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T18

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T18](../trace/IP-tsv-T18.md) → **MA-TSV-REPAIR** · primary · SS-TSV-REPAIR

[tsv/T18 · Meet timing after rerouting a damaged wire](../sdd/TSV.md#ip-tsv-t18)

Measure delay and throughput along the repaired path at the worst supported operating conditions.

**RTL Implementation** · absent · [rtl/hbf/hbf_die_pins.sv L58](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L58)

**Verification** · [V-tsv-T18](../trace/V-tsv-T18.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T18)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate
