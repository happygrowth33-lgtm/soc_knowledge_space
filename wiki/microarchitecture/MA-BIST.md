# Self-test sequencer

[All plans](index.md) · [MA-BIST in the dashboard](../../index.html#ma/MA-BIST) · Draft · Revision `9082b807eff4`

## Micro Architecture Planning

**Interface** · Admin command and test range

Check the selected window before issuing destructive cycles. Route a health check through the read path only.

**Control, limits and open checks** · Define busy, timeout and abort behavior. Sample guard addresses before and after an interrupted test.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_test.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-admin_bist

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-hbf-admin_bist](../trace/IP-hbf-admin_bist.md) → **MA-BIST** · primary · SS-BIST

[need/admin_bist · Run a built-in memory test](../sdd/HBF.md#ip-hbf-admin_bist)

Check pattern writes, scanning, fault detection and reporting against the vendor test plan. Record the decision if the feature is omitted.

Other plans · [MA-TSV-ADMIN](MA-TSV-ADMIN.md)

**RTL Implementation** · deferred · [rtl/hbf/hbf_csr.sv L375](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L375)

**Verification** · [V-hbf-admin_bist](../trace/V-hbf-admin_bist.md) · deferred · 1/1 criteria passed · 1 evidence records · [Revalidation · unchanged](../../sdd.html#need/admin_bist)

- clause/admin_bist_1697 · [test/tb/hbf_csr/test_cmd.py::bist_and_capacity](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/admin_bist

**PnR** · Physical scope for this IP

- [PNR-optional](../trace/PNR-optional.md) · separate

### IP-sys-S18

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S18](../trace/IP-sys-S18.md) → **MA-BIST** · primary · SS-BIST

[sys/S18 · Prevent a destructive self-test during normal use](../sdd/SYS.md#ip-sys-s18)

Require explicit authorization and exclusive access before a test can modify stored data.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-sys-S18](../trace/V-sys-S18.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S18)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-sys-S19

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S19](../trace/IP-sys-S19.md) → **MA-BIST** · primary · SS-BIST

[sys/S19 · Limit a write test to its selected range](../sdd/SYS.md#ip-sys-s19)

Write and read the selected test pattern and compare the data outside the test region before and after.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-sys-S19](../trace/V-sys-S19.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S19)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-sys-S20

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S20](../trace/IP-sys-S20.md) → **MA-BIST** · primary · SS-BIST

[sys/S20 · Run a read-only health check](../sdd/SYS.md#ip-sys-s20)

Confirm that a diagnostic read reports faults without changing stored data.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-sys-S20](../trace/V-sys-S20.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S20)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-sys-S21

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S21](../trace/IP-sys-S21.md) → **MA-BIST** · primary · SS-BIST

[sys/S21 · Recover from a self-test that stops responding](../sdd/SYS.md#ip-sys-s21)

Force a timeout, report the fault and verify that the channel can return to service safely.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-sys-S21](../trace/V-sys-S21.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S21)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-tsv-T22

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T22](../trace/IP-tsv-T22.md) → **MA-BIST** · shared · SS-BIST

[tsv/T22 · Keep diagnostic results consistent](../sdd/TSV.md#ip-tsv-t22)

Repeat the same fault at boot, through a management command and through self-repair. Compare the reported locations.

Other plans · [MA-TSV-ADMIN](MA-TSV-ADMIN.md) · [MA-TSV-DIAG](MA-TSV-DIAG.md)

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-tsv-T22](../trace/V-tsv-T22.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#tsv/T22)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate
