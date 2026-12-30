# HBF base die and block results · 31 December 2026

> This page preserves the second run. The [latest recheck](Retiming.md) replaces its FF values for current comparisons, adds six layouts and documents a later KV260 test.

[Browse the layouts](../engineering.html#gds) · [Current block results](gds.csv) · [KV260 run](../runs/2026-12-31-reset/README.md) · [PDNSim data](../engineering/records/grid.json) · [Private archive catalog](../engineering/records/archives/gds-20261231-followup.json) · [First run](GDS.md)

**The reset candidate passed on the KV260 and in two more routed gate replays.** The 900 ps ASIC target remains open. The HBF base die now contains detailed layouts at 160 positions. It still needs channel routing, hard interfaces and full-die verification.

## What changed on the die?

![Channel positions on the HBF die and a close-up of the five reviewed macros](hbf-placement.svg)

KLayout replaced four upper-metal views with earlier routed layouts. Each of the 16 channels contains four read directories, four read ports, one block manager and one write controller. The partial GDS has one top cell, `hbf_base_die`, and 604 cell definitions. That count describes the layout hierarchy. It cannot be added to the package's standard cell count.

The [geometry report](../engineering/records/die-detail.json) records a zero polygon XOR area for the four matches across ten layers, including the outline. The writer reopened the file, checked the hierarchy, bounds and reference counts, and compared upper layers again. An independent [reference reader](../engineering/gds/verify_placement.py) checked the file restored from storage against the old drawing. It reproduced the same units, coordinates, rotations and reflections for all 16 channel references and the 14 reviewed macro references per channel. The [placement data](../engineering/records/die-placements.json) drives the figure. Empty space in the figure omits unrelated geometry.

**ECC remains open.** The decoder differed on M4, V4 and M5. All 64 positions retained the earlier upper-metal view. Recover the matching routed revision or route the affected interfaces again before replacing it. UCIe PHY, vertical interconnect, analog and stack pads, channel routing and additional outlines remain unfinished. The newer experimental routes below have independent footprints. None was substituted into the die. Full-die DRC, LVS, timing, power integrity and tapeout approval remain open.

## Which requirements ran on hardware?

[KV-003](../engineering/records/jobs/KV-003/job.json) ran `K26-RESET` at 100 MHz on the physical KV260 revB. The board returned the expected word for each of 512 seeds and completed 32,768 reads. Its log records the original firmware running after the test. The source set `rtl-728958050c09da73` is shared by the FPGA build and the three ASIC reset layouts. The five design files and the diagnostic shell were checked separately. This is a working candidate based on commit `6dd5fdac2c`. The [reset edits](../engineering/gds/reset_candidate.py) are isolated from the reviewed source.

| Requirement | KV260 evidence | What still needs a test |
|---|---|---|
| [need/retry](../engineering.html#req/need%2Fretry) | Scenario · failed first fill followed by one successful retry | Physical levels, retry exhaustion and payload integrity |
| [nand/N29](../engineering.html#req/nand%2FN29) | Scenario · cancelled offers, correct buffer and stop on success | Host-directed retry and terminal errors |
| [need/read_status](../engineering.html#req/need%2Fread_status) | Component · directory status after success | All host response codes and returned data |
| [NAND-BW-02](../engineering.html#req/NAND-BW-02) | Component · 32 planes and stalled grants | Sustained bandwidth and independent LUN progress |

The probe models flash replies. The four observations repeat earlier requirement coverage. Across all FPGA runs, nine distinct IP requirements have board evidence. There is no new product acceptance decision. [Verilator](../runs/2026-12-31-reset/verilator.log) and [XSim](../runs/2026-12-31-reset/xsim.log) agree with the [board](../runs/2026-12-31-reset/fpga/board.log) and the earlier KV-002 reference. All three routed reset layouts also reproduced the 512 expected responses in zero-delay gate simulation. The two original failing probe runs remain visible in the ledger.

## What changed in place and route?

The Seoul worker ran 21 more OpenROAD implementations. Together with the [first batch](GDS.md), this gives **34 fresh routes and 12 exports of earlier DEFs** for seven top modules. All 46 passed the connectivity screen and reported zero detailed-route violations. The independent 266-rule GDS screen found markers in every file. Sixteen layouts met both target corners, all variants of two blocks. A cell-origin marker still needs a library or rule review.

**The fast corner needs a library review.** The [ten input headers](../engineering/records/conditions.json) match the SHA-256 manifests for both GDS batches. All five SS files declare 0.63 V at 100 °C. Four FF files declare 0.77 V at 0 °C, while SIMPLE declares 0.70 V at 25 °C. Preserve the raw results as a timing screen. Obtain a consistent characterized FF set and repeat extracted timing and power analysis before accepting a margin, especially the +0.416 ps RX hold value.

Values below are measured at the original target. Setup and hold are the worst slack across SS and FF in ps. The electrical column gives the larger slew and capacitance violation count. Cells exclude fillers and taps. Wire markers are a subset of all final GDS markers.

| Candidate and reports | Cells | Target ps | Setup | Hold | Electrical | Wire markers before → after | All markers |
|---|---:|---:|---:|---:|---:|---:|---:|
| [UCIe link state machine](../engineering/records/streamout/gds-link-guard-p2via.json) | 821 | 1,000 | +178.367 | +9.408 | 0 | 33 → 0 | 1,171 |
| [Read plane](../engineering/records/streamout/gds-plane-guard-p2via.json) | 880 | 900 | +169.961 | +6.808 | 0 | 44 → 0 | 471 |
| [32-plane reset probe](../engineering/records/streamout/gds-reset-guard-p2via.json) | 30,563 | 900 | −172.827 | +9.704 | 0 | 4,006 → 872 | 18,573 |
| [Read directory](../engineering/records/streamout/gds-read_q-guard-p2via.json) | 33,559 | 900 | −401.987 | +1.699 | 8 | 4,467 → 736 | 19,693 |
| [UCIe RX at 139 µm](../engineering/records/streamout/gds-rx-139-guard-p2via.json) | 33,126 | 1,000 | −667.652 | +0.416 | 0 | 2,108 → 118 | 4,780 |
| [Program plane ECO](../engineering/records/streamout/gds-program-eco.json) | 32,990 | 900 | −421.562 | +3.208 | 6 | 2,910 → 3,034 | 26,870 |
| [Write directory ECO](../engineering/records/streamout/gds-writefix-eco.json) | 46,268 | 900 | −753.914 | −2.843 | 2 | 4,945 → 4,951 | 33,370 |

The [router experiment](../engineering/gds/next_route.py) varied M4 pitch and via access on the two small blocks. The guarded recipe uses 96 nm M4 pitch, via placement within M1 pins, 27 nm V1 spacing and a tighter M1 corner constraint in a routing-only LEF. The final checker kept the original rules. Both small blocks cleared the wire markers. The read plane also cleared them with the V1 change alone on the same pitch and pin settings. This result does not justify waiving cell-origin errors.

**ECO trade-offs.** The program repair improved setup by 97.843 ps and reduced the worst electrical count from 142 to 6. The write repair improved setup by 147.539 ps and introduced a hold failure. The [first reset repair](../engineering/records/streamout/gds-reset-eco.json) also introduced a hold failure of 4.544 ps. The guarded reset route recovered positive hold and cleared the 13 electrical violations of the original layout. UCIe RX hold improved from −6.450 to +0.416 ps. Its small margin and negative SS setup both need attention.

**Clock sensitivity.** The [22 additional STA measurements](../engineering/records/gds-clock-check.json) reuse the exact routed database and corner SPEF. At 1,150 ps the guarded probe had +77.173 ps worst setup. At 1,700 ps RX had +32.348 ps. The directory and program experiments retained electrical issues even at longer periods. These trials leave all target clocks unchanged.

## How much power did the reset probe draw in the model?

OpenROAD used extracted parasitics and PDNSim strap sources. Eight zero-delay vectors provided switching activity for 512 completed reads. The activity clock was normalized to 900 ps even where SS timing misses. These results estimate a specific workload. They cannot establish achievable frequency, measured silicon power or chip-level IR and EM margins.

| Route | SS power mW | FF power mW | SS VDD / VSS drop mV | FF VDD / VSS drop mV |
|---|---:|---:|---:|---:|
| Original reset | 8.942 | 14.637 | 0.713 / 0.749 | 1.08 / 1.13 |
| Reset ECO | 8.986 | 14.708 | 0.713 / 0.749 | 1.08 / 1.13 |
| Guarded reset | 8.988 | 14.711 | 0.750 / 0.801 | 1.14 / 1.21 |

The guarded probe had 104,945 annotated pins and two unannotated pins. VDD and VSS maxima can occur at different positions. PDNSim used 0.63 V for SS and 0.70 V for FF at the supply boundary. The FF libraries have mixed nominal conditions, so treat FF power and IR drop as provisional. The read directory, read plane and link state machine used default activity. Those six reports carry warning `STA-2402` because register activity did not converge after 50 passes. Rerun with representative vectors before using those estimates for design decisions. There are no approved block budgets here.

## Retrieve the evidence

The [new catalog](../engineering/records/archives/gds-20261231-followup.json) indexes 1,250 files in 30 private packages. It includes implementation inputs, OpenROAD logs, reports, gate replays, the FPGA package, the die and the power studies. The catalog and summaries live in Git. Retrieve a file into a new path with authenticated storage access.

```sh
python3 tools/context.py K26-RESET --full
python3 tools/context.py gds-reset-guard-p2via --full
catalog=engineering/records/archives/gds-20261231-followup.json
python3 tools/engineering/archive.py restore "$catalog" gds-die-detail die/hbf_base_die_partial.gds.gz hbf_base_die_partial.gds.gz --bucket "$SOC_PNR_BUCKET"
python3 tools/engineering/archive.py restore "$catalog" gds-reset-guard-p2via layout/probe.gds probe.gds --bucket "$SOC_PNR_BUCKET"
```

The restored partial die was byte-identical to the output. Its SHA-256 is `e321037210a5fe5c00d7fbf66d9171e8037526133468023a2a4c92a7e0f1f134`. The [SQL examples](../db/engineering_queries.sql) compare implementations and query the board and power evidence.
