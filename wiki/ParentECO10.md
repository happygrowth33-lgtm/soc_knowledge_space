# ECO10 parent routing and partial GDS

[Dashboard](../engineering.html#gds) · [All parent runs](parent-runs.csv) · [ECO9 controls](ParentECO9.md) · [KV260 retry test](RetryECO10.md)

**All 18 OpenROAD trials reached global routing. None met the 1 ns timing and congestion targets.** Moving eight memories reduced read overflow by 47.5% against the same placement recipe with the original floorplan. The best read setup result still missed the slow corner target by 6,090.174 ps. Keep the trials as experiments. The partial GDS retains the previous parent checkpoints.

## Why run P&R again?

ECO10 varies physical implementation on three existing mapped netlists. Each input `locked.v` matches the [earlier synthesis manifest](evidence/eco9/models.json) by SHA-256. The [platform hashes](evidence/eco10/platform.json) match ECO9 as well. The ECO number identifies this batch of work. Follow the model link to identify the RTL.

| Trial label | Model | Netlist SHA-256 prefix | Mapped standard cells | Hard macros | Trials |
|---|---|---|---:|---:|---:|
| baseline | [ECO8 read](../engineering.html#rtl/eco8-read) | `2aa0600f789b` | 62,065 | 56 | 7 |
| reset | [ECO9 read with reset changes](../engineering.html#rtl/eco9-reset) | `a59fd72dc72a` | 61,695 | 56 | 7 |
| data | [ECO8 data](../engineering.html#rtl/eco8-data) | `0c07ab06f9ae` | 83,727 | 11 | 4 |

Seventeen trials placed the design again and built a new clock tree. The eighteenth, `iterate / data`, resumed from the `tile / data` CTS database with SHA-256 prefix `e66d5d7ebd26`. That pair isolates the effect of two additional congestion iterations. The [run records](evidence/eco10/runs.json) identify the source checkpoint, settings, constraints, power estimates, worst path endpoints and archive for each build.

## Which versions match the design files?

At 14:12 UTC on 31 December 2026, the [worktree check](evidence/eco10/worktree.json) hashed 28 distinct RTL files in a checkout based on `6dd5fdac`, including local edits. The ECO8 read and data inputs matched all 7 and 17 listed RTL files respectively. ECO9 reset differed in `hbf_rd_core.sv`. ECO9 lanes also differed in `hbf_rd_fill.sv`. Both RTL files used in the KV-016 probe matched. Paths shared by more than one version are counted once in the capture.

The [RTL version page](../engineering.html#rtl/eco9-reset) and `eng_parent_checkout_review` show these dated observations. The build table compares against the separate imported snapshot `0b531130`. Keep those two comparisons separate. External memory models, wrappers, constraints and physical recipes need their own checks. A match on the listed RTL files alone cannot certify a whole checkout or authorize reuse of timing results.

### What changed in the synchronized design?

The [design commit](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/commit/adbdae87028454664a39f33ec55fdc32b1b54b9e) differs from the [local observation](evidence/eco10/worktree.json) on 7 of 28 paths. The [design manifest](evidence/eco10/sdd.json) records hashes computed directly from Git blobs. Use capture `SDD-adbdae87` for that commit and `ECO10` for the local worktree.

| Build inputs | Files that differ from the synchronized design |
|---|---|
| ECO8 read | `hbf_rd_fill.sv`, `hbf_rd_xbar.sv` |
| ECO8 data | `hbf_cmd.sv`, `hbf_wr_dat.sv`, `hbf_wr_pln.sv` |
| ECO7 adapter | `ucie_adapter_pkg.sv` |
| KV-016 | `hbf_rd_plane.sv` |

To qualify the design commit, rerun the affected functional checks and compare newly synthesized linked netlists. Rebuild placement when the linked logic or relevant physical inputs change. Repeat the board probe for a different read plane before attributing its result to that version. The [revalidation queue](V8.md) tracks the wider requirements impact. Equal requirement records across repositories do not imply that their local RTL files match.

## What changed in each trial?

| Trial | Change from its reference |
|---|---|
| tile | Divide rows into virtual bins for legalization, targeting 180 sites (9.72 µm) per bin. Keep the ECO9 control buffer cluster size of 12. |
| settle | Start with tile. Clear estimated repeater reservations and reset congestion prices for the last three of 36 placement rounds. |
| relax | Reduce the settle density targets for bands, channels and edges from 66%, 63% and 50% to 54%, 49% and 42%. |
| lane | Keep settle settings. Move the two inner memory columns apart by 2.592 µm each in read groups 2 and 3. Eight memories move. |
| wide | Apply the lane shift in all four read groups. Sixteen memories move. |
| clean | Keep the original settle floorplan and exclude 3,627 row fragments shorter than 0.9 µm. |
| rail | Apply the short row filter to wide. The filter tests placement sensitivity. |
| iterate | Keep the tile data clock tree and add two global routing iterations. All other trials use zero extra iterations. |

The [floorplan checks](evidence/eco10/floor.json) measured the space left after a 0.540 µm halo on each side. The center gap grew from 4.104 to 9.288 µm in each shifted group. Each adjacent gap shrank from 4.104 to 1.512 µm. All 56 read macros retained their orientations and stayed on the 0.432 µm grid. This tradeoff makes pin access in the narrower gaps a priority for detailed routing.

All eight lane, wide, clean and rail runs passed OpenROAD’s VDD and VSS connectivity checks after CTS. The other ten runs have no new grid check. These results leave local pin access, power integrity and electrical signoff open.

## Compare global routing estimates

Each run uses a 1,000 ps clock propagated after CTS, M2–M7 for signals and M4–M7 for clocks. Standard cell counts below come from the route guide checkpoint and exclude macros. Overflow measures excess demand on routing resources. Zero is the target. The four slack columns report worst setup and hold at the slow (SS) and fast (FF) corners. Negative values indicate violations. All 36 corner reports completed. Detailed routing, extracted timing and signoff DRC remain open.

### Read parent

| Trial / model | Standard cells | Overflow | SS setup ps | SS hold ps | FF setup ps | FF hold ps |
|---|---:|---:|---:|---:|---:|---:|
| [tile / baseline](../engineering.html#build/eco10-tile-baseline) | 71,040 | 2,896,288 | −9,262.263 | −883.224 | −7,005.873 | −513.039 |
| [settle / baseline](../engineering.html#build/eco10-settle-baseline) | 70,175 | 3,160,370 | −9,675.175 | −1,067.462 | −7,971.245 | −712.171 |
| [relax / baseline](../engineering.html#build/eco10-relax-baseline) | 70,188 | 2,721,788 | −9,146.101 | −942.211 | −7,753.704 | −625.714 |
| [lane / baseline](../engineering.html#build/eco10-lane-baseline) | 70,187 | 1,660,155 | −6,962.960 | −786.800 | −5,031.634 | −523.613 |
| [wide / baseline](../engineering.html#build/eco10-wide-baseline) | 71,040 | 1,756,357 | −6,538.481 | −1,080.404 | −4,257.353 | −713.136 |
| [clean / baseline](../engineering.html#build/eco10-clean-baseline) | 71,036 | 3,281,651 | −11,560.947 | −945.546 | −10,777.285 | −660.447 |
| [rail / baseline](../engineering.html#build/eco10-rail-baseline) | 70,198 | 1,827,415 | −6,314.998 | −930.851 | −5,358.211 | −647.450 |
| [tile / reset](../engineering.html#build/eco10-tile-reset) | 69,835 | 2,850,348 | −8,780.967 | −1,113.585 | −6,254.500 | −743.047 |
| [settle / reset](../engineering.html#build/eco10-settle-reset) | 69,841 | 2,902,776 | −9,336.870 | −1,141.219 | −6,444.794 | −769.573 |
| [relax / reset](../engineering.html#build/eco10-relax-reset) | 70,722 | 2,798,134 | −9,369.870 | −963.248 | −7,116.170 | −654.420 |
| [lane / reset](../engineering.html#build/eco10-lane-reset) | 70,728 | 1,678,322 | −7,923.340 | −1,088.809 | −4,260.504 | −746.767 |
| [wide / reset](../engineering.html#build/eco10-wide-reset) | 70,713 | 1,683,035 | −6,090.174 | −994.331 | −4,874.998 | −679.711 |
| [clean / reset](../engineering.html#build/eco10-clean-reset) | 70,728 | 3,287,525 | −10,466.208 | −1,013.362 | −6,264.698 | −705.717 |
| [rail / reset](../engineering.html#build/eco10-rail-reset) | 70,722 | 1,740,491 | −6,860.196 | −932.324 | −4,055.614 | −594.788 |

**The largest improvement came from opening the middle gap.** On the ECO8 read netlist, changing only the floorplan from settle to lane cut mean movement during the first legalization from 8.486 to 0.707 µm. M3 overflow fell from 1,948,504 to 843,643. Overall overflow fell from 3,160,370 to 1,660,155 and SS setup improved by 2,712.215 ps. Against the [ECO9 read control](../engineering.html#build/eco9-control-baseline), lane reduced overflow by 43.2% and gained 1,527.749 ps in SS setup.

**Wide on the reset model gave the best SS setup.** It gained 2,700.136 ps and cut overflow by 41.4% against the [ECO9 reset control](../engineering.html#build/eco9-control-reset). Hold still missed by 994.331 ps at SS and 679.711 ps at FF. Rail achieved the best FF setup on this model but increased overflow and lost 770.022 ps of SS setup compared with wide.

### Data parent

| Trial / model | Standard cells | Overflow | SS setup ps | SS hold ps | FF setup ps | FF hold ps |
|---|---:|---:|---:|---:|---:|---:|
| [tile / data](../engineering.html#build/eco10-tile-data) | 88,609 | 1,157,565 | −7,616.967 | −1,103.563 | −3,276.551 | −599.727 |
| [settle / data](../engineering.html#build/eco10-settle-data) | 88,612 | 1,213,409 | −8,762.279 | −1,165.939 | −4,040.469 | −649.788 |
| [relax / data](../engineering.html#build/eco10-relax-data) | 90,030 | 1,678,594 | −8,550.549 | −1,241.242 | −3,738.172 | −683.792 |
| [iterate / data](../engineering.html#build/eco10-iterate-data) | 88,609 | 1,199,271 | −9,808.039 | −1,222.762 | −5,006.411 | −695.243 |

**Tile had the lowest data overflow and best setup in this batch.** Relative to the [ECO9 data control](../engineering.html#build/eco9-control-data), overflow fell from 1,901,092 to 1,157,565 and SS setup gained 1,095.882 ps. SS hold lost 88.000 ps. Reusing that clock tree with two extra routing iterations added 41,706 units of overflow and cost 2,191.072 ps in SS setup.

## What reached the partial GDS?

The [ECO10 assembly](evidence/eco10/assembly.json) still uses the ECO8 read and data parents at CTS and the routed ECO7 adapter. None of the 18 parent trials entered the stream. The new geometry connects additional upper-level nets within each of 16 channels.

| Per channel | Nets |
|---|---:|
| Retained from the earlier stream | 13,113 |
| Added in ECO10 | 8,717 |
| Drawn in total | 21,830 of 54,008 (40.42%) |
| Still open | 32,178 |

The [routing summary](evidence/eco10/summary.json) attributes 3,431 additions to route → link and 2,048 to control → route. The [contact check](evidence/eco10/contacts.json) covers 43,660 endpoint contacts per channel. KLayout and [independent gdstk readback](evidence/eco10/independent.json) agree on 1,532 layout cells and zero unresolved references. The stream still contains 29 abstract cell types. Drawn nets and endpoint contacts alone cannot establish full-chip connectivity or timing closure.

[KV-016 on KV260](RetryECO10.md) matched 512 expected status words across 32,768 clocks for stale retry handling in one read plane. That result covers the plane behavior exercised by the probe. The ASIC parent timing and routing gates remain open.

## Next tests

1. **Read timing.** Start from lane on the baseline model. The worst SS setup path has 56 loads on `_104728_/QN` and 244.166 fF on `_058645_/Y`. Compare a local buffer split against a stronger driver, one change per run. Keep the same clock and floorplan. Check the [endpoint comparison](evidence/eco10/links.json), capacitance, slew, recovery, setup and hold at both corners.
2. **Read access.** Compare pin access and local power rail connectivity around the 1.512 µm gaps on wide and rail with the reset netlist. Record inaccessible pins and supply discontinuities before adopting the short row filter.
3. **Data routing.** Start from tile. M3 accounts for 567,866 units of overflow and M2 for 319,673. Map the hotspots to macro pins and power straps, then test one local placement adjustment against the saved control. Keep the routing iteration count fixed.

Require zero global overflow and nonnegative setup and hold at both corners before promoting a parent to detailed routing. Track detailed-route violations, extracted timing, connectivity and the remaining upper-level nets separately.

## Which earlier build should I compare?

Use [wide / reset](../engineering.html#build/eco10-wide-reset) as an example. The [ECO9 reset control](../engineering.html#build/eco9-control-reset) used the same RTL and linked netlist. Moving to the new physical implementation reduced overflow by 1,189,536 and improved SS setup by 2,700.136 ps. To isolate the effect of the reset RTL under the wide settings, use [wide / baseline](../engineering.html#build/eco10-wide-baseline). These are different comparisons. Neither run supplied the parent geometry in the GDS.

```sql
SELECT build, label, start_reason, reference_run, matched_rtl_baseline,
       overflow_delta, round(ss_setup_delta_ps, 3) AS setup_gain_ps
FROM eng_parent_physical_delta
WHERE build IN ('eco10-wide-reset','eco10-iterate-data');

SELECT u.revision, u.predecessor, u.drawn, u.remaining, u.sha256,
       v.label, p.build, p.stage, p.def_sha256
FROM eng_upper_revision u
JOIN eng_candidate_parent p ON p.revision=u.predecessor
JOIN rtl_version v ON v.id=p.version
WHERE u.revision='ECO10';
```

The [run export](parent-runs.csv) lists each build hash, linked netlist, input version, recipe, restart hash, comparison builds and GDS use. The [change checker](ParentCI.md) can compare an imported snapshot or a local tree. Use the [archive inventory](../engineering/records/archives/gds-20261231-eco10.json) to locate original ODB, DEF, timing and power reports, Vivado checkpoints and the compressed [GDS](../engineering.html#archive/gds-eco10-assembly). Git stores the hashes and the object generations. The private Seoul bucket holds the large originals.
