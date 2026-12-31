# ECO11 UCIe adapter layout

[Build and route reports](../engineering.html#build/eco11-adapter-syncadapter) · [Standalone GDS archive](../engineering.html#archive/gds-eco11-adapter) · [Source comparison](SynthesisECO11.md) · [Partial base die](ChannelECO11.md)

**The adapter is fully routed and its geometry matches the routed netlist at the SRAM pins. Timing and design rules still fail.** The [ECO11 base die](evidence/eco11/assembly.json) retains the routed ECO7 adapter. The new stream is a standalone engineering result.

## Why the adapter needed a fresh route

The [synthesis comparison](evidence/eco11/synthesis.json) identifies one changed input to the physical adapter, `ucie_adapter_pkg.sv` from design commit `adbdae87`. Both versions use the banked receiver from ECO7. The linked netlist changed from `e15d35f04fea` to `0c433a5e43e6`. The new model has 62,266 mapped standard cells, 101 fewer than the ECO7 model. The pin locations, 16 retry SRAMs and 950 ps clock target stayed the same.

OpenROAD placed the new netlist, repaired electrical limits, built the clock tree and reached zero global overflow. The router reduced its marker count from 20,563 to zero. Both power grids passed the OpenROAD connectivity check.

## What is in the GDS?

The [stream record](evidence/eco11/adapter-stream.json) identifies the routed DEF and the compressed and uncompressed GDS by SHA-256. Restore `adapter_local/ucie_adapter_wrap_ECO11.gds.gz` from [the layout archive](../engineering.html#archive/gds-eco11-adapter). KLayout and gdstk reopened the file and checked the hierarchy.

| Item | Result |
|---|---:|
| Top cell | `ucie_adapter_wrap` |
| Footprint | 435.456 × 86.400 µm |
| GDS cell definitions | 81 |
| Standard cell instances after routing | 72,586 |
| SRAM instances with LEF outlines and M4 pin metal | 16 |
| Signal terminals | 8,631 |
| M7 supply stripes | 101 VDD and 101 VSS |
| Missing or empty cell definitions | 0 |

The [independent connectivity check](evidence/eco11/adapter-connect.json) extracted conductor groups from the GDS and compared them with `detail/routed.v`. It matched all 72,602 instances and checked 78,775 nets and 375,298 pins. It found no opens, shorts or vias without metal. VDD and VSS each form one connected piece. One unattached 44 nm M4 fragment remains on `clknet_6_17__leaf_clk` at (46.801, 42.432) µm. The checker reports this fragment separately. The SRAM interiors remain abstract, so transistor-level LVS is still open.

## Does timing close at 950 ps?

No. The [manifest](evidence/eco11/adapter-manifest.json) links the exact layout and routed netlist to both extracted corners. Negative slack indicates a timing violation.

| Corner | Global setup ps | Global hold ps | Extracted setup ps | Extracted hold ps | Extracted electrical violations |
|---|---:|---:|---:|---:|---:|
| Slow (SS) | −1,750.987 | −250.892 | −1,769.841 | −162.091 | 196 |
| Fast (FF) | −406.363 | −6.577 | −377.278 | −36.891 | 1 |

The [route archive](../engineering.html#archive/gds-eco11-adapter-syncadapter) keeps global estimates under `runs/adapter/syncadapter/` and `ff/`. Use `detail/` and `fast/` for the extracted SS and FF paths respectively.

- **SS setup.** In `detail/paths-max.rpt` the path from `_110848_` to `_109766_` passes through 34 stages named `wire`, `fanout` or `load_slew`. Their reported delay increments sum to 2,362.823 ps. Test a shallower tree that groups nearby loads, then compare electrical limits and hold at both corners.
- **SS hold.** The `lp_wake_req` input reaches `_108858_/D` in 0.144 ps after the input arrival. Evaluate local hold buffering on that branch and check the reset recovery and removal paths to the same register.
- **FF I/O.** The worst setup path ends at `r_lp_data[1976]`. The worst hold path ends at `r_lp_data[1652]`. Check the output drivers against the same I/O delays and loads.

Both extracted power reports carry warning `STA-2402`. Activity propagation through registers failed to converge after 50 passes. Treat the vectorless estimates of 74.6 mW at SS and 89.7 mW at FF as provisional. A representative switching trace is needed before using them for a power budget.

## Why does DRC still fail?

OpenROAD's final route report has zero markers. The [independent ASAP7 check](evidence/eco11/adapter-deck.json) ran 266 rules across 45 windows on the written stream. The full geometry check includes standard cell shapes, terminal metal and tap coverage. It found **301,081 violations**.

| Group | Count | What to inspect |
|---|---:|---|
| Transistors beyond 30 µm of a well tap | 256,953 | The stream has zero tap cells. Insert compatible taps, legalize and reroute. |
| Other cell markers | 29,422 | Review cell boundaries, placement gaps and via spacing against the library. |
| Wire markers | 14,706 | Start with 12,774 M4 markers, then inspect M5, V1 and M1. |

Open `adapter_local/deck.lyrdb.gz` in KLayout to locate the 44,128 individual geometry markers. The 256,953 tap violations are counted separately under `latchup` in the JSON. Before integrating this adapter, repeat extraction, timing, connectivity and independent design-rule checks after the fixes and replace the abstract memories with qualified layouts.

## Query the same physical revision

Join on `build` to keep global estimates, extracted timing and GDS checks on the same implementation. The stream digest identifies the compressed file in the private archive.

```sql
SELECT h.build, h.label, h.period_ps, h.netlist_sha256, x.corner,
       e.setup_ps AS global_setup_ps, e.hold_ps AS global_hold_ps,
       x.setup_ps AS extracted_setup_ps, x.hold_ps AS extracted_hold_ps,
       g.std_cells, g.sram_instances, g.connected, g.router_drc,
       g.violations AS deck_violations, g.in_base_die, g.signoff,
       g.archive, g.member, g.sha256
FROM eng_adapter_stream g
JOIN eng_parent_history h USING (build)
JOIN eng_adapter_extraction x USING (build)
JOIN eng_parent_estimate e USING (build, corner)
WHERE g.build = 'eco11-adapter-syncadapter'
ORDER BY x.corner DESC
```
