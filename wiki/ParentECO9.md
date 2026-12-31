# Why did P&R run again?

[Open the dashboard](../engineering.html#gds) · [Download all parent runs](parent-runs.csv) · [See the last partial GDS](ParentECO8.md) · [Review the board test](../engineering.html#build/kv260-region)

**Keep the ECO8 partial GDS for review.** Two ECO9 read variants went through synthesis, placement, clock tree synthesis and global routing. Neither passed the 1 ns timing and congestion gates. The stream still uses ECO8 read and data checkpoints at CTS and the routed ECO7 adapter. It has 16 channels and 40,895 open connections per channel. Detailed-route DRC, extracted timing and full-chip release remain open.

## What changed in each run?

| Run type | Count | Input and decision |
|---|---:|---|
| [Reset](../engineering.html#build/eco9-control-reset) and [segmented mask](../engineering.html#build/eco9-control-lanes) | 2 | Each changed source set received its own mapped netlist, floorplan, placement, CTS and routing estimates. |
| [Read control](../engineering.html#build/eco9-control-baseline) and [data control](../engineering.html#build/eco9-control-data) | 2 | Run the exact ECO8 netlists again to establish the baseline under the same flow. |
| Physical restarts | 12 | Three alternatives for each of the four netlists start from its own saved placement. Each input ODB must match the source checkpoint by SHA-256. |

The [source manifests](evidence/eco9/models.json) distinguish 62,065 mapped read cells in ECO8, 61,695 in [eco9-reset](../engineering.html#rtl/eco9-reset) and 67,669 in [eco9-lanes](../engineering.html#rtl/eco9-lanes). The data control retains 83,727 mapped cells. The counts exclude hard macros. The dashboard also shows post-CTS standard cells separately from checkpoint instance counts including macros.

The [read core](../engineering/gds/eco9/hbf_rd_core.sv) keeps six independent release paths in the ASIC netlist. The second experiment also splits the [fill mask](../engineering/gds/eco9/hbf_rd_fill.sv) into eight groups of 64 bits and uses 768 local key buffers across the read parent. Both keep the pipeline depth. The reset-only variant uses the [ECO8 fill](../engineering/gds/eco8/hbf_rd_fill.sv).

## Compare one variable at a time

These are OpenROAD global routing estimates with a 1,000 ps clock, propagation after CTS, M2–M7 signal routing and zero extra congestion iterations. The controls use a fanout threshold of 64 and clusters of 12. The dense runs use 10 and 6 respectively. Long uses a pre-CTS wire repair with a 180 µm limit. Span inserts explicit repeaters on long connections. The [run evidence](evidence/eco9/runs.json) records the SS and FF constraints, power estimates, total negative slack and path endpoints.

| Implementation | Standard cells | Overflow | SS setup ps | SS hold ps | FF setup ps | FF hold ps |
|---|---:|---:|---:|---:|---:|---:|
| ECO8 read control | 71,050 | 2,921,965 | −8,490.709 | −812.138 | −6,527.556 | −521.431 |
| Reset control | 69,601 | 2,872,571 | −8,790.310 | −1,048.755 | −6,164.500 | −698.602 |
| Mask control | 76,894 | 3,085,312 | −12,546.354 | −1,103.441 | −7,987.818 | −755.157 |
| ECO8 read dense | 76,982 | 3,164,986 | −8,358.070 | −820.716 | −6,024.083 | −540.425 |
| [Reset dense](../engineering.html#build/eco9-dense-reset) | 75,486 | 3,092,796 | −8,043.535 | −978.829 | −6,929.192 | −640.038 |
| ECO8 data control | 89,398 | 1,901,092 | −8,712.849 | −1,015.563 | −4,109.208 | −490.217 |
| [ECO8 data long](../engineering.html#build/eco9-long-data) | 123,451 | 3,124,696 | −4,265.609 | −1,164.648 | −1,369.813 | −601.348 |

At the control settings the reset change improves SS recovery by 546.063 ps, while the worst SS setup path loses 299.601 ps. With denser buffering the reset change gains 314.535 ps in SS setup and reduces overflow by 72,190 relative to the dense ECO8 read. FF setup loses 905.109 ps and both holds worsen. For data, long wire repair gains 4,447.240 ps in SS setup and adds 1,223,604 units of overflow. The next physical experiment should localize the high-capacitance read logic and data controls before adding more repeaters.

The [endpoint checks](evidence/eco9/links.json) collapse non-inverting tree buffers and compare non-supply terminals against the original DEF. Span includes its added repeaters. The long check ends at the branch tree before automatic repair. These comparisons provide a connectivity check at the recorded stage. Power is vectorless and excludes a measured workload.

## Why the checker changed

The 32-plane random test failed on both ECO8 read and ECO9 lanes with seed 909. The failing command and NAND traces were byte-identical between builds. A matching write can invalidate a failed resident row before the host asks for the next retry level. The next sense must start at zero. If both slots are invalid, reuse of the older one can leave the younger failed tag in place. The earlier checker forgot this second tag. The [corrected checker](../engineering/gds/eco9/ref.py) retains the write history. For overlapping commands where ordering at the plane is unobservable, only a matching invalidation after a failed sense can admit the restart. [17 directed checks](../engineering/gds/eco9/check_retry.py) include nine expected rejections. See [the retry behavior](guide.md) and [nand/N30](trace/V-nand-N30.md).

| Final simulation, seed 909, LAY=1 | ECO8 read | Reset | Lanes |
|---|---:|---:|---:|
| 32 planes, SCR=0 | 30/30 | No run | 30/30 |
| 128 planes, SCR=1 | 30/30 | 30/30 | 30/30 |

All five runs use the RTL decoder. For SCR=1 the expected array data uses the independent writer model. Both trace hashes agree across all versions tested in each configuration. [Regression records](evidence/eco9/regression.json) preserve earlier failures and link each rerun to its checker. The 150 test executions reuse scenarios across configurations.

[KV-015](evidence/eco9/kv260.json) compared the portable release logic and the 512-bit mask on KV260. The board agreed with the Python model, both Verilator configurations and XSim for 512 seeds and 32,768 steps. [Vivado](evidence/eco9/fpga.json) reported +6.351 ns setup, +0.019 ns hold, zero routing errors and zero DRC violations for the probe. The [board log](evidence/eco9/board.log) confirms firmware restoration, an unchanged boot file digest and package removal. This result covers components only. It carries no NAND traffic, ASIC timing or product acceptance credit.

## Check a new checkout

Run from the knowledge repository. The first command returns a nonzero status on changed or missing RTL. It compares the listed parent RTL only. Review generated declarations, child abstracts, libraries, synthesis options, clock constraints and physical recipes independently. A change to the testbench alone calls for regression. A changed source calls for simulation and synthesis. Reuse placement only with the same linked netlist and compatible floorplan, placement inputs and tool setup.

```sh
python3 tools/engineering/impact.py /path/to/design eco8-read eco8-data
python3 tools/context.py eco9-dense-reset --full
python3 tools/context.py KV-015 --full
python3 engineering/gds/eco9/check_retry.py
```

At capture, all seven read RTL files and 17 data RTL files in the working design matched the ECO8 parent manifests. Three read inputs and two data inputs sit outside that comparison. These hashes describe working files. The committed design review has its own identity.

```sql
SELECT build, label, start_reason, matched_rtl_baseline, resumed_from,
       restart_stage, restart_sha256, in_candidate
FROM eng_parent_lineage WHERE batch='eco9' ORDER BY build;

SELECT label, command, passed, failed, checker_sha256, supersedes, current
FROM eng_parent_test_history ORDER BY label, command, current;

SELECT h.build, e.corner, e.setup_ps, e.hold_ps, t.recovery_ps,
       t.startpoint, t.endpoint, e.power_mw, h.overflow, h.archive
FROM eng_parent_history h JOIN eng_parent_estimate e USING(build)
JOIN eng_parent_timing_path t USING(build,corner)
WHERE h.batch='eco9' ORDER BY h.build, e.corner;
```

The [private archive catalog](../engineering/records/archives/gds-20261231-eco9.json) pins 20 objects totaling 2,684,546,176 compressed bytes. The [offline restore view](../engineering.html#archive/gds-eco9-dense-reset) lists each member and its restore command. The 68 checkpoint pairs and the 32 corner reports remain specific to these runs.
