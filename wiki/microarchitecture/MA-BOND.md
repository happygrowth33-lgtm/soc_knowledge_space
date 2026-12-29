# Stack connectivity

[All plans](index.md) · [MA-BOND in the dashboard](../../index.html#ma/MA-BOND) · Draft · Revision `41323ab52ae7`

## Micro Architecture Planning

**Interface** · Bond map, keepouts and supply grid

Transform the bit and power map for each die orientation. Carry spare sites through the assembly drawing.

**Control, limits and open checks** · Compare extracted delays and crosstalk with the vertical timing budget. Require cycling and yield evidence outside RTL.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_die.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-tsv-T11

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T11](../trace/IP-tsv-T11.md) → **MA-BOND** · shared · SS-BOND

[tsv/T11 · Evaluate one spare for every 32 signals](../sdd/TSV.md#ip-tsv-t11)

Test every single failure in each proposed group and record the cost of the extra wires.

Other plans · [MA-TSV-REPAIR](MA-TSV-REPAIR.md)

**RTL Implementation** · absent · [rtl/hbf/hbf_base_die.sv L88](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L88) · [rtl/hbf/hbf_base_die.sv L107](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L107)

**Verification** · [V-tsv-T11](../trace/V-tsv-T11.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T11)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T23

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-tsv-T23](../trace/IP-tsv-T23.md) → **MA-BOND** · primary · SS-BOND

[tsv/T23 · Check die order and mirrored connections](../sdd/TSV.md#ip-tsv-t23)

Compare the assembled stack against its intended die order, orientation and signal map.

Other plans · [MA-QUAL](MA-QUAL.md)

**RTL Implementation** · unknown · [rtl/hbf/hbf_base_die.sv L88](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L88)

**Verification** · [V-tsv-T23](../trace/V-tsv-T23.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T23)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-tsv-T24

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-tsv-T24](../trace/IP-tsv-T24.md) → **MA-BOND** · primary · SS-BOND

[tsv/T24 · Meet the vertical link timing and noise limits](../sdd/TSV.md#ip-tsv-t24)

Measure delay, crosstalk and skew on the extracted stack interconnect across operating corners.

**RTL Implementation** · unknown · [rtl/hbf/hbf_die_pins.sv L5](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L5)

**Verification** · [V-tsv-T24](../trace/V-tsv-T24.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T24)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-tsv-T25

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-tsv-T25](../trace/IP-tsv-T25.md) → **MA-BOND** · primary · SS-BOND

[tsv/T25 · Provide enough power and ground connections](../sdd/TSV.md#ip-tsv-t25)

Check the current in power vias and the return path under simultaneous activity.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-tsv-T25](../trace/V-tsv-T25.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T25)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-tsv-T26

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-tsv-T26](../trace/IP-tsv-T26.md) → **MA-BOND** · primary · SS-BOND

[tsv/T26 · Protect sensitive structures near the bonds](../sdd/TSV.md#ip-tsv-t26)

Check stress keep-out areas and bond alignment against the assembly limits.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-tsv-T26](../trace/V-tsv-T26.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T26)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-tsv-T27

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-tsv-T27](../trace/IP-tsv-T27.md) → **MA-BOND** · primary · SS-BOND

[tsv/T27 · Keep connections intact through thermal cycling](../sdd/TSV.md#ip-tsv-t27)

Measure continuity and resistance before and after temperature cycling.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-tsv-T27](../trace/V-tsv-T27.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T27)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-tsv-T28

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-tsv-T28](../trace/IP-tsv-T28.md) → **MA-BOND** · primary · SS-BOND

[tsv/T28 · Estimate how spare wires affect stack yield](../sdd/TSV.md#ip-tsv-t28)

Compare repair coverage and assembly yield for the proposed spare allocation using measured fault patterns.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-tsv-T28](../trace/V-tsv-T28.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T28)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate
