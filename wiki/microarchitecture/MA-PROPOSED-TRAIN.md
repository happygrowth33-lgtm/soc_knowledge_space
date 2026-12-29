# Lane training and repair

[All plans](index.md) · [MA-PROPOSED-TRAIN in the dashboard](../../index.html#ma/MA-PROPOSED-TRAIN) · Proposed · Revision `681cb93412c3`

## Micro Architecture Planning

**Interface** · Sideband, lane map and calibrator

Establish sideband first and negotiate repair and timing before releasing the main link.

**Control, limits and open checks** · Force a lane swap and recalibrate under load. Verify byte identity after recovery.

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-UCIE-LANE

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-TRAIN](../trace/SS-TRAIN.md) → [IP-UCIE-LANE](../trace/IP-UCIE-LANE.md) → **MA-PROPOSED-TRAIN** · proposed · SS-TRAIN

[UCIE-LANE · Put every byte back on the right lane](../sdd/UCIe.md#ip-ucie-lane)

Drive each lane separately and in bursts. Compare the recovered bytes and valid signal on both normal and reversed connections.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-LANE](../trace/V-UCIE-LANE.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-LANE)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · external

- [PNR-phy](../trace/PNR-phy.md) · external

### IP-UCIE-RECAL

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-TRAIN](../trace/SS-TRAIN.md) → [IP-UCIE-RECAL](../trace/IP-UCIE-RECAL.md) → **MA-PROPOSED-TRAIN** · proposed · SS-TRAIN

[UCIE-RECAL · Keep traffic safe during recalibration](../sdd/UCIe.md#ip-ucie-recal)

Change temperature and voltage during a recalibration request. Check that the link resumes safely or reports a failure without replaying stale data.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-RECAL](../trace/V-UCIE-RECAL.md) · conditional · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-RECAL)

**PnR** · Physical scope for this IP

- [PNR-phy](../trace/PNR-phy.md) · external

### IP-UCIE-REPAIR

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-TRAIN](../trace/SS-TRAIN.md) → [IP-UCIE-REPAIR](../trace/IP-UCIE-REPAIR.md) → **MA-PROPOSED-TRAIN** · proposed · SS-TRAIN

[UCIE-REPAIR · Agree on the replacement lanes](../sdd/UCIe.md#ip-ucie-repair)

Break data, clock, track and valid wires. Both partners must choose the same replacements and report a fault when they run out of spares.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-REPAIR](../trace/V-UCIE-REPAIR.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-REPAIR)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · external

- [PNR-phy](../trace/PNR-phy.md) · external

### IP-UCIE-SBINIT

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-TRAIN](../trace/SS-TRAIN.md) → [IP-UCIE-SBINIT](../trace/IP-UCIE-SBINIT.md) → **MA-PROPOSED-TRAIN** · proposed · SS-TRAIN

[UCIE-SBINIT · Start the sideband before the main link](../sdd/UCIe.md#ip-ucie-sbinit)

Delay or disconnect a partner during reset and sideband setup. The PHY must recover or report a training error within the allowed time.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-SBINIT](../trace/V-UCIE-SBINIT.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-SBINIT)

**PnR** · Physical scope for this IP

- [PNR-phy](../trace/PNR-phy.md) · external

### IP-UCIE-TRAIN

[ARD-10](../trace/ARD-10.md) → [SOC-10](../trace/SOC-10.md) → [SS-TRAIN](../trace/SS-TRAIN.md) → [IP-UCIE-TRAIN](../trace/IP-UCIE-TRAIN.md) → **MA-PROPOSED-TRAIN** · proposed · SS-TRAIN

[UCIE-TRAIN · Agree on signal timing and link speed](../sdd/UCIe.md#ip-ucie-train)

Exercise every training stage, including voltage, timing, deskew and speed selection. A failed stage must prevent the link from entering Active.

**RTL Implementation** · unassessed · No reviewed RTL location

**Verification** · [V-UCIE-TRAIN](../trace/V-UCIE-TRAIN.md) · planned · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#UCIE-TRAIN)

**PnR** · Physical scope for this IP

- [PNR-phy](../trace/PNR-phy.md) · external
