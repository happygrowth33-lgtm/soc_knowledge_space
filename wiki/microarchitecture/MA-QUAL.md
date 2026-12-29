# Production qualification

[All plans](index.md) · [MA-QUAL in the dashboard](../../index.html#ma/MA-QUAL) · Draft · Revision `8b57c5b545f7`

## Micro Architecture Planning

**Interface** · Package fixtures and test records

Map each production condition to a stimulus, a measured response and a device identifier.

**Control, limits and open checks** · Record failing lots and environmental corners. Keep fixture results separate from logic simulation.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_test.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-sys-S25

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-sys-S25](../trace/IP-sys-S25.md) → **MA-QUAL** · primary · SS-QUAL

[sys/S25 · Use the correct ESD limits for each connection](../sdd/SYS.md#ip-sys-s25)

Check external pins and connections between dies against the limits for their own package interfaces.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-sys-S25](../trace/V-sys-S25.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S25)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-sys-S26

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-sys-S26](../trace/IP-sys-S26.md) → **MA-QUAL** · primary · SS-QUAL

[sys/S26 · Protect power bumps at the package boundary](../sdd/SYS.md#ip-sys-s26)

Confirm that the external protection network covers each required power path.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-sys-S26](../trace/V-sys-S26.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S26)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-sys-S27

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-sys-S27](../trace/IP-sys-S27.md) → **MA-QUAL** · primary · SS-QUAL

[sys/S27 · Support reliability estimates with measurements](../sdd/SYS.md#ip-sys-s27)

Trace the failure-rate estimates to sample size, operating conditions and measured device life.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-sys-S27](../trace/V-sys-S27.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S27)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-sys-S28

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-sys-S28](../trace/IP-sys-S28.md) → **MA-QUAL** · primary · SS-QUAL

[sys/S28 · Trace each die through assembly](../sdd/SYS.md#ip-sys-s28)

Record screening results, die identity and assembly stage so a failed stack can be traced to its components.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-sys-S28](../trace/V-sys-S28.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S28)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-sys-S29

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-sys-S29](../trace/IP-sys-S29.md) → **MA-QUAL** · primary · SS-QUAL

[sys/S29 · Test the worst combined operating conditions](../sdd/SYS.md#ip-sys-s29)

Measure timing, voltage and temperature together under the most demanding supported workload.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-sys-S29](../trace/V-sys-S29.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S29)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-sys-S30

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-sys-S30](../trace/IP-sys-S30.md) → **MA-QUAL** · primary · SS-QUAL

[sys/S30 · Match the assembled package to the board](../sdd/SYS.md#ip-sys-s30)

Compare the final pin assignment, orientation and electrical connections with the board design.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-sys-S30](../trace/V-sys-S30.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S30)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-sys-S38

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S38](../trace/IP-sys-S38.md) → **MA-QUAL** · primary · SS-QUAL

[sys/S38 · Identify incompatible hardware revisions](../sdd/SYS.md#ip-sys-s38)

Mix supported and unsupported revisions. Confirm that firmware detects the interface version before enabling traffic.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-sys-S38](../trace/V-sys-S38.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S38)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate

### IP-tsv-T23

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-tsv-T23](../trace/IP-tsv-T23.md) → **MA-QUAL** · shared · SS-QUAL

[tsv/T23 · Check die order and mirrored connections](../sdd/TSV.md#ip-tsv-t23)

Compare the assembled stack against its intended die order, orientation and signal map.

Other plans · [MA-BOND](MA-BOND.md)

**RTL Implementation** · unknown · [rtl/hbf/hbf_base_die.sv L88](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L88)

**Verification** · [V-tsv-T23](../trace/V-tsv-T23.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T23)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate
