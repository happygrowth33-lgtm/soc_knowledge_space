# Repair command sequencer

[All plans](index.md) · [MA-TSV-ADMIN in the dashboard](../../index.html#ma/MA-TSV-ADMIN) · Draft · Revision `76151e216195`

## Micro Architecture Planning

**Interface** · Repair capability and result registers

Validate repair requests against capabilities. Publish completion and diagnostics for the same transaction.

**Control, limits and open checks** · Read status during a busy operation and after reset. Compare the reported map with the applied selection.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_top.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-admin_bist

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-hbf-admin_bist](../trace/IP-hbf-admin_bist.md) → **MA-TSV-ADMIN** · shared · SS-TSV-ADMIN

[need/admin_bist · Run a built-in memory test](../sdd/HBF.md#ip-hbf-admin_bist)

Check pattern writes, scanning, fault detection and reporting against the vendor test plan. Record the decision if the feature is omitted.

Other plans · [MA-BIST](MA-BIST.md)

**RTL Implementation** · deferred · [rtl/hbf/hbf_csr.sv L375](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L375)

**Verification** · [V-hbf-admin_bist](../trace/V-hbf-admin_bist.md) · deferred · 1/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#need/admin_bist)

- clause/admin_bist_1697 · [test/tb/hbf_csr/test_cmd.py::bist_and_capacity](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_bist

**PnR** · Physical scope for this IP

- [PNR-optional](../trace/PNR-optional.md) · separate

### IP-tsv-T19

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T19](../trace/IP-tsv-T19.md) → **MA-TSV-ADMIN** · primary · SS-TSV-ADMIN

[tsv/T19 · Report which repairs the hardware supports](../sdd/TSV.md#ip-tsv-t19)

Read HS_REP_CAP and compare the reported capabilities with the implemented repair paths.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-tsv-T19](../trace/V-tsv-T19.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T19)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T20

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T20](../trace/IP-tsv-T20.md) → **MA-TSV-ADMIN** · primary · SS-TSV-ADMIN

[tsv/T20 · Run a self-repair request](../sdd/TSV.md#ip-tsv-t20)

Issue SELF_REP and check the selected channel, operation state and completion response.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-tsv-T20](../trace/V-tsv-T20.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T20)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T21

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T21](../trace/IP-tsv-T21.md) → **MA-TSV-ADMIN** · primary · SS-TSV-ADMIN

[tsv/T21 · Report the result of each repair](../sdd/TSV.md#ip-tsv-t21)

Compare SELF_REP_RESULTS with the injected faults and the mapping actually used on the next transfer.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-tsv-T21](../trace/V-tsv-T21.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T21)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T22

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T22](../trace/IP-tsv-T22.md) → **MA-TSV-ADMIN** · primary · SS-TSV-ADMIN

[tsv/T22 · Keep diagnostic results consistent](../sdd/TSV.md#ip-tsv-t22)

Repeat the same fault at boot, through a management command and through self-repair. Compare the reported locations.

Other plans · [MA-BIST](MA-BIST.md) · [MA-TSV-DIAG](MA-TSV-DIAG.md)

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-tsv-T22](../trace/V-tsv-T22.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T22)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate
