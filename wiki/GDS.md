# ASAP7 block layouts · 31 December 2026 · first batch

The [current results](Retiming.md) include the fast-corner recheck and six additional candidates. The [follow-up](Closure.md) adds the partial die, 21 routing trials, power analysis and a new board test. This page preserves the initial results. The [library audit](../engineering/records/conditions.json) found mixed nominal conditions within the FF set. Read FF slack as a screening result.

[Interactive results](../engineering.html#gds) · [Current layout ledger](gds.csv) · [Archive catalog](../engineering/records/archives/gds-20261231.json) · [Queries](../db/engineering_queries.sql) · [Package inventory](physical/index.md)

**13 new routes reached GDS.** These cover seven top modules, including a diagnostic harness. We also converted 12 earlier read directory DEFs without changing their routes. All 25 have matching top cells, components and port labels. The independent connectivity check reported no faults, and each layout has a single connected piece for each supply. Two blocks met the requested clock at both corners. Every layout has geometry markers that need review.

This work covers predictive ASAP7 block designs. The existing [HBF die drawing](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/gds/README.md) remains a floorplan reference. It has 16 channel instances and 16 UCIe PHY frames. The updated blocks have no approved replacement footprints or top-level routing. The [package gaps](physical/gaps.csv) include BIST, a processor with memory and the test port on the base die. A complete die requires integrated hard macros and interfaces, top routing and power checks, full timing closure and signoff DRC and LVS. No tapeout approval or requirement acceptance follows from these results.

## What met the target?

Each link opens the archived check summaries. Clock periods and slack are in ps. The table shows the minimum setup and hold across SS and FF and the larger of the two slew and capacitance violation counts. Cells exclude fillers and taps. All new routes have zero OpenROAD detailed-route violations. Wire markers come from a separate check on the final GDS.

| Build | Cells | Period | Setup | Hold | Electrical | Wire markers | Gate replay |
|---|---:|---:|---:|---:|---:|---:|---|
| [UCIe link state](../engineering/records/streamout/gds-link.json) | 825 | 1,000 | +181.783 | +12.177 | 0 | 33 | — |
| [HBF read plane](../engineering/records/streamout/gds-plane.json) | 879 | 900 | +158.618 | +4.047 | 0 | 44 | — |
| [Read directory](../engineering/records/streamout/gds-read.json) | 33,019 | 900 | −661.620 | +2.088 | 32 | 4,274 | Pass |
| [Registered directory](../engineering/records/streamout/gds-read_q.json) | 33,630 | 900 | −572.452 | +8.337 | 3 | 4,467 | — |
| [Registered directory after ECO](../engineering/records/streamout/gds-read_q-eco.json) | 33,957 | 900 | −410.586 | +8.988 | 0 | 4,547 | — |
| [Program plane](../engineering/records/streamout/gds-program.json) | 32,882 | 900 | −519.405 | +9.394 | 142 | 2,910 | — |
| [Write directory, 120 µm](../engineering/records/streamout/gds-writefix.json) | 46,043 | 900 | −901.453 | +1.062 | 69 | 4,945 | — |
| [Write directory, 128 µm](../engineering/records/streamout/gds-writefix-128.json) | 45,660 | 900 | −964.442 | −1.506 | 60 | 4,707 | — |
| [UCIe RX, 125 µm](../engineering/records/streamout/gds-rx-125.json) | 32,619 | 1,000 | −716.643 | −22.528 | 36 | 2,106 | — |
| [UCIe RX, 139 µm](../engineering/records/streamout/gds-rx-139.json) | 33,759 | 1,000 | −682.752 | −6.450 | 8 | 2,108 | — |
| [Original probe](../engineering/records/streamout/gds-probe.json) | 29,851 | 900 | −140.574 | +24.134 | 7 | 3,830 | Fail |
| [Probe after physical ECO](../engineering/records/streamout/gds-probe-eco.json) | 29,989 | 900 | −130.291 | +24.486 | 0 | 3,698 | Fail |
| [Reset candidate](../engineering/records/streamout/gds-reset.json) | 30,362 | 900 | −206.361 | +15.546 | 13 | 4,006 | Pass |

A dash means no gate replay for that exact implementation. The directory experiments use 32 planes. The probe incorporates the diagnostic shell. These counts overlap and represent alternative builds. Keep the package total at the [V10.1 projection](physical/index.md).

## What changed after the replay failed?

The original probe and the reset candidate matched the 512 saved board cases in local Verilator RTL runs. Four-state Icarus simulation exposed a difference. For seed `15a3` the original probe first showed unknown status bits at cycle 18. Its mapped and routed logic reached cycle 334 with `XX20014e` instead of `8020014e`. The physical ECO cleared the electrical count and still failed that case.

The [isolated reset experiment](../engineering/gds/reset_candidate.py) initializes the payload and queue storage, grant tags, selections and diagnostic pipeline state. It leaves the upstream working tree intact. All 512 cases then matched the saved status and completion time in zero-delay gate simulation, covering 32,768 completions in 169,677 cycles. The standalone routed directory also passed with a behavioral shell. Both used the **same** [KV-002 log](../engineering/records/jobs/KV-002/run.log). The board was not reprogrammed for this run. This test excludes delay annotation, equivalence proof and a fresh FPGA build. The reset changes require review for reset distribution, memory inference and performance before adoption.

## Timing experiments

[Fourteen STA observations](../engineering/records/gds-sweep.json) reuse the exact routed databases and extracted parasitics. Replaying the 900 ps baseline reproduced the published slacks. At 1,150 ps the reset candidate reached +43.639 ps SS setup and +15.546 ps FF hold. Its 13 SS electrical violations remain. The registered directory ECO still missed SS setup by 53.543 ps at 2,100 ps, then reached +42.457 ps at 2,500 ps. Its interface constraints scale with the period. These measurements leave the approved targets unchanged.

## How to inspect the evidence

- Local Yosys 0.64 and Slang produced the mapped netlists. Google Cloud in Seoul ran OpenROAD `26Q4-5064-g53b84b1bfd` for placement, clock trees, routing, filler insertion, extraction and both corners. Power reports use estimated activity and include convergence warnings. Keep them outside calibrated power budgets.
- KLayout, [the pinned ORFS flow](https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts/tree/e6d1da77a540ea5a06ab35155dd2dccda34c57bf/flow) and the RVT library produced the streams. The first pass left some pin markers without drawn metal. The final [stream script](../engineering/gds/stream.py) materializes the pin shapes and reads the output with gdstk. Use the `layout/` directory for final evidence. Some `route/` directories also preserve the initial diagnostic export.
- The repository's geometry engine applies 266 rules to the final artwork. The [reset stream](../engineering/records/streamout/gds-reset.json) contains 21,707 markers, including 4,006 attributed to wires. Inspect `layout/deck.lyrdb.gz` in the KLayout marker browser. Connectivity compares the geometry with the routed netlist. It excludes device-level LVS.
- The baseline write runs stopped on an unroutable constant. The [cleanup](../engineering/gds/clean_unused.py) checks that four undefined internal bit assignments have no loads before removing them. The RX retry uses a larger buffer limit and 10 ps hold margin. Negative hold remains open. The archive `gds-attempts` keeps the unsuccessful runs.
- The [build records](../engineering/records/builds) pin source files, parameters and configuration. The RTL workspace included local changes. Treat the listed hashes as authoritative. The [recipe](../engineering/gds/README.md) explains the inputs, layout checks and restoration.

```sh
python3 tools/context.py gds-reset --full
python3 tools/context.py UCIE-HDR --full
python3 tools/engineering/archive.py restore engineering/records/archives/gds-20261231.json gds-reset layout/probe.gds reset-probe.gds --bucket "$SOC_PNR_BUCKET"
```

The 29 new private objects hold 985 files. The catalog records SHA-256 and GCS generation. Two large composite objects were downloaded by generation and verified against every member. Git stores the evidence and recipes. The archive requires authorized access.
