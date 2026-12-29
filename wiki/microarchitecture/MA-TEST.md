# Test port selection

[All plans](index.md) · [MA-TEST in the dashboard](../../index.html#ma/MA-TEST) · Draft · Revision `31e58a3c8829`

## Micro Architecture Planning

**Interface** · IEEE 1500 and direct access

Decode the selected channel and gate test controls before connecting them to functional signals.

**Control, limits and open checks** · Verify isolation of all other channels during selection, exit and reset.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/hbf_test.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-hbf-test_ports

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-hbf-test_ports](../trace/IP-hbf-test_ports.md) → **MA-TEST** · primary · SS-TEST

[need/test_ports · Control access to the manufacturing test ports](../sdd/HBF.md#ip-hbf-test_ports)

Check IEEE 1500 and direct access for pin selection, channel isolation, locking, reset and timing in the chosen product configuration.

Other plans · [MA-ACCESS](MA-ACCESS.md)

**RTL Implementation** · deferred · No reviewed RTL location

**Verification** · [V-hbf-test_ports](../trace/V-hbf-test_ports.md) · deferred · No reviewed criteria · 0 evidence records · [Revalidation · unchanged](../../sdd.html#need/test_ports)

**PnR** · Physical scope for this IP

- [PNR-optional](../trace/PNR-optional.md) · separate

### IP-sys-S15

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S15](../trace/IP-sys-S15.md) → **MA-TEST** · primary · SS-TEST

[sys/S15 · Select one channel through the IEEE 1500 port](../sdd/SYS.md#ip-sys-s15)

Exercise each instruction and verify that only the addressed channel responds.

**RTL Implementation** · absent · No reviewed RTL location

**Verification** · [V-sys-S15](../trace/V-sys-S15.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S15)

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

### IP-sys-S16

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S16](../trace/IP-sys-S16.md) → **MA-TEST** · shared · SS-TEST

[sys/S16 · Keep direct access locked](../sdd/SYS.md#ip-sys-s16)

Set the access lock and check that subsequent requests cannot clear it before the permitted reset.

Other plans · [MA-ACCESS](MA-ACCESS.md)

**RTL Implementation** · full · [rtl/hbf/hbf_csr_regs.sv L252](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L252) · [rtl/hbf/hbf_csr_regs.sv L253](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L253)

**Verification** · [V-sys-S16](../trace/V-sys-S16.md) · pass · 1/1 criteria passed · 3 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S16)

- clause/mmio_3770 · [test/tb/hbf_csr/test_regs.py::things_that_happen](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3770 · [test/tb/hbf_die/test_review_rst.py::test_review_100mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/mmio
- clause/mmio_3770 · [test/tb/hbf_die/test_review_rst.py::test_review_200mhz](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json) · pass · evaluated under need/mmio

**PnR** · Physical scope for this IP

- [PNR-missing](../trace/PNR-missing.md) · separate

Design mapping

- `rtl/hbf/hbf_csr_regs.sv` → hbf_mgt (enclosing)
