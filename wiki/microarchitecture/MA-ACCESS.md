# Access interlocks

[All plans](index.md) · [MA-ACCESS in the dashboard](../../index.html#ma/MA-ACCESS) · Draft · Revision `2f87a271a1fd`

## Micro Architecture Planning

**Interface** · Debug lock

Route production unlock and test selects through a common privilege check.

**Control, limits and open checks** · Start locked. Attempt the same access through every alternate port after relock.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_test.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-test_ports

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-hbf-test_ports](../trace/IP-hbf-test_ports.md) → **MA-ACCESS** · shared · SS-ACCESS

[need/test_ports · Control access to the manufacturing test ports](../sdd/HBF.md#ip-hbf-test_ports)

Check IEEE 1500 and direct access for pin selection, channel isolation, locking, reset and timing in the chosen product configuration.

Other plans · [MA-TEST](MA-TEST.md)

**RTL Implementation** · deferred · No reviewed RTL location

**Verification** · [V-hbf-test_ports](../trace/V-hbf-test_ports.md) · deferred · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#need/test_ports)

**PnR** · Physical scope for this IP

- [PNR-optional](../trace/PNR-optional.md) · separate

### IP-sys-S16

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S16](../trace/IP-sys-S16.md) → **MA-ACCESS** · primary · SS-ACCESS

[sys/S16 · Keep direct access locked](../sdd/SYS.md#ip-sys-s16)

Set the access lock and check that subsequent requests cannot clear it before the permitted reset.

Other plans · [MA-TEST](MA-TEST.md)

**RTL Implementation** · full · [rtl/hbf/hbf_csr_regs.sv L252](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L252) · [rtl/hbf/hbf_csr_regs.sv L253](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L253)

**Verification** · [V-sys-S16](../trace/V-sys-S16.md) · pass · 1/1 criteria passed · 3 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S16)

- clause/mmio_3770 · [test/tb/hbf_csr/test_regs.py::things_that_happen](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3770 · [test/tb/hbf_die/test_review_rst.py::test_review_100mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3770 · [test/tb/hbf_die/test_review_rst.py::test_review_200mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/mmio

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

Design mapping

- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)

### IP-sys-S17

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S17](../trace/IP-sys-S17.md) → **MA-ACCESS** · primary · SS-ACCESS

[sys/S17 · Block alternate paths when direct access is off](../sdd/SYS.md#ip-sys-s17)

Exercise all documented control paths and verify that a disabled test port remains inaccessible.

**RTL Implementation** · partial · [rtl/hbf/hbf_csr_regs.sv L253](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L253)

**Verification** · [V-sys-S17](../trace/V-sys-S17.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S17)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

Design mapping

- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)

### IP-sys-S23

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S23](../trace/IP-sys-S23.md) → **MA-ACCESS** · primary · SS-ACCESS

[sys/S23 · Enforce the production debug policy](../sdd/SYS.md#ip-sys-s23)

Check that a device leaving manufacturing exposes only the debug functions allowed for its lifecycle state.

**RTL Implementation** · unknown · No reviewed RTL location

**Verification** · [V-sys-S23](../trace/V-sys-S23.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S23)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate
