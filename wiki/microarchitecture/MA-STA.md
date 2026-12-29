# Clock and reset crossings

[All plans](index.md) · [MA-STA in the dashboard](../../index.html#ma/MA-STA) · Draft · Revision `cb7f843d0171`

## Micro Architecture Planning

**Interface** · Clock constraints and synchronizers

Enumerate source and destination domains and constrain each crossing. Review reset release independently of data synchronization.

**Control, limits and open checks** · Sweep phase shifts from 1,152 to 1,760 ps and a failing control case. Check 1.15 GHz blocks and 500 MHz controller pre-route.

[Design background](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/layout.md) · RTL revision `c7a349799b76` · Evidence review `92dd1d8558c7`

Planning notes describe intended behavior. Check each IP record for evidence. An accepted layout applies only to the recorded block and run.

## IP Requirement → Micro Architecture → RTL Implementation → Verification → PnR

### IP-npu-R17

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R17](../trace/IP-npu-R17.md) → **MA-STA** · primary · SS-STA

[npu/R17 · Allow for clock skew between tiles](../sdd/NPU.md#ip-npu-r17)

Transfer data without errors across phase shifts of 1,152 to 1,760 ps. Check that the test can detect a violation outside the range.

Other plans · [MA-BRIDGE](MA-BRIDGE.md)

**RTL Implementation** · full · [rtl/soc/gray_port.sv L83](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/gray_port.sv#L83) · [rtl/soc/ss_port.sv L123](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ss_port.sv#L123)

**Verification** · [V-npu-R17](../trace/V-npu-R17.md) · gap · 0/3 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R17)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate

### IP-npu-R18

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R18](../trace/IP-npu-R18.md) → **MA-STA** · primary · SS-STA

[npu/R18 · Meet the synthesis clock targets](../sdd/NPU.md#ip-npu-r18)

Check each required block at 1.15 GHz or above and the controller at 500 MHz or above under typical pre-route conditions.

**RTL Implementation** · partial · [rtl/attn/attn_tile.sv L20](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/attn/attn_tile.sv#L20) · [rtl/soc/ctl_tile.sv L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ctl_tile.sv#L92)

**Verification** · [V-npu-R18](../trace/V-npu-R18.md) · gap · 0/2 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#npu/R18)

**PnR** · Physical scope for this IP

- [PNR-attn_tile](../trace/PNR-attn_tile.md) · wires drawn · [Historical wires drawn · attn_tile_asap7_1000_cg](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L114)

- [PNR-system](../trace/PNR-system.md) · separate

Design mapping

- `rtl/attn/attn_tile.sv` → attn_tile (block)

### IP-sys-S05

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-sys-S05](../trace/IP-sys-S05.md) → **MA-STA** · shared · SS-STA

[sys/S05 · Generate stable clocks from the external reference](../sdd/SYS.md#ip-sys-s05)

Check the input frequency, internal clock conversion and startup behavior before releasing reset.

Other plans · [MA-CLK](MA-CLK.md)

**RTL Implementation** · partial · [rtl/hbf/hbf_base_die.sv L116](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L116)

**Verification** · [V-sys-S05](../trace/V-sys-S05.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S05)

**PnR** · Physical scope for this IP

- [PNR-package](../trace/PNR-package.md) · separate

### IP-sys-S37

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S37](../trace/IP-sys-S37.md) → **MA-STA** · primary · SS-STA

[sys/S37 · Check every clock and reset crossing](../sdd/SYS.md#ip-sys-s37)

Review each crossing and exercise reset release at different clock phases.

**RTL Implementation** · partial · [rtl/hbf/hbf_sync.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_sync.sv#L1) · [rtl/hbf/hbf_sync_rst.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_sync_rst.sv#L1) · [rtl/soc/gray_port.sv L83](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/gray_port.sv#L83)

**Verification** · [V-sys-S37](../trace/V-sys-S37.md) · gap · 0/1 criteria passed · 0 evidence records · [Revalidation · unchanged](../../sdd.html#sys/S37)

**PnR** · Physical scope for this IP

- [PNR-system](../trace/PNR-system.md) · separate
