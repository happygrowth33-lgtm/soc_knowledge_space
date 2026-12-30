# Reproduce a block stream

[Measured results and limits](../../wiki/GDS.md) · [Build descriptors](../records/builds) · [Final checks](../records/streamout) · [Source fingerprints](kit.json)

The run used the design workspace based on `6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2`, local RTL edits, Yosys 0.64 with Slang, a 32-vCPU Google Cloud worker in Seoul, OpenROAD `26Q4-5064-g53b84b1bfd`, ORFS revision `e6d1da77a540ea5a06ab35155dd2dccda34c57bf`, KLayout `0.30.4-1` and gdstk `1.0.3`. Standard-cell layouts use the ASAP7 RVT 7.5-track kit. The [private catalog](../records/archives/gds-20261231.json) holds exact member names. Use the authorized Seoul bucket through `SOC_PNR_BUCKET` or a local cache.

## Restore and inspect

Run this at the knowledge repository root. The restore utility validates the package and its contents. The output path must be new.

```sh
catalog=engineering/records/archives/gds-20261231.json
python3 tools/engineering/archive.py restore "$catalog" gds-reset layout/probe.gds reset.gds --bucket "$SOC_PNR_BUCKET"
python3 tools/engineering/archive.py restore "$catalog" gds-reset layout/deck.lyrdb.gz reset.lyrdb.gz --bucket "$SOC_PNR_BUCKET"
```

The expected GDS SHA-256 is `0db76dbf6bb9832e30a861899ee989e0012320d3b4cf8d8b5d903c379314ff4a`. The [build descriptor](../records/builds/gds-reset.json) identifies the routed DEF and exact RTL inputs. The [stream record](../records/streamout/gds-reset.json) binds the DEF to the final GDS, cell inventory, labels, connectivity, rule checks and gate replay.

## Rebuild in an empty work directory

1. Restore the `gds-methods` members under `stage/`, including `checks/`, `bench/` and `flow/`. Obtain the kit, Liberty corners and RC files under `stage/flow/kit`, `stage/flow/lib` and `stage/flow/ff`. Verify [their hashes](kit.json). Supply `env.sh` defining the absolute `OPENROAD` executable, `ORFS_FLOW` directory and Python environment with KLayout and gdstk. The checks also need a C++ compiler. Keep all source and build inputs local.
2. Choose a build. For `gds-reset` copy the `synth/` members to `stage/new/reset/` and link `lib` there to `../../flow/lib`. The archived `mapped.v` is the actual input. To synthesize again, run Yosys with the Slang plugin and `-s synth.ys` in that folder. The [candidate generator](reset_candidate.py) can also derive these sources from the original `stage/new/probe/`. Its changes include the diagnostic shell. For write runs [clean_unused.py](clean_unused.py) expects the original write netlist. ECO runs require the named parent global-route checkpoint.
3. Run the following commands from the clean work directory. The route script creates new run directories. An independent replay uses the [archived vectors](../records/jobs/KV-002/run.log). Use the four-state output for gate comparisons. A failed run or a nonempty fault dictionary requires review.

```sh
source env.sh
python3 stage/route.py reset
bash stage/finalize.sh reset
python3 stage/replay.py reset
```

Inspect `final/reset/stream.json`, `connect.json`, `deck.json` and `replay/reset/result.json`. Physical results can vary with tool versions, platform and scheduling. A fresh run needs a new build ID. The separate [STA sweep](sta.py) expects the three completed runs `reset`, `probe-eco` and `read_q-eco`. The [RTL script](rtl.sh) uses Verilator 5 on a local host. Its outputs are in `gds-rtl`. The [OpenROAD runner](route.py) preserves the two corner reports, including vectorless power estimates. Input and output delays for individual directory and write paths also depend on the archived SDC files.

An earlier run with the same top name can have different RTL, pin positions and die bounds. Match the archived DEF hash and build ID before using a stream. The 12 `gds-v10_*` packages refer to `route-*` DEFs in the [earlier catalog](../inputs/archive.json). They contain no newly routed logic.

## Follow-up recipes

Use the [follow-up report](../../wiki/Closure.md) and [catalog](../records/archives/gds-20261231-followup.json) together with the original layout catalog. Run these experiments on a fresh copy of the tool workspace. The shell environment and baseline paths are described above. New attempts need new paths. The archived route TCL and input hashes are authoritative for each build.

- [next_route.py](next_route.py) runs from `stage/` beside `flow/` and `new/`. Each `-eco` candidate resumes the baseline `ss/grt.odb`. Each `-guard-p2via` variant starts from mapped logic and writes a per-run LEF. Check the final GDS with the unchanged library and geometry rules. Keep placement, timing and detailed routing reports with the final stream.
- [clock_check.py](clock_check.py) runs in `s2/` from the workspace root. It loads each original routed database and the corresponding corner SPEF. It changes only the timing experiment. The original target is replayed before any alternate period is interpreted.
- [power.py](power.py) runs from the workspace root with the route directory names as arguments. Its reset cases use the first eight reference vectors and a 900 ps clock. Review VCD coverage and check the power reports for convergence warnings. To reconstruct the compact summary from the six archive packages, put each `power/` directory under `<restored>/<route-name>/` so that `ss/` and `ff/` are direct children of the route name. From the knowledge repository root run `python3 -m tools.engineering.grid_report <restored> --check`.
- [stitch.py](stitch.py) expects the source drawing at `stage/hbf_base_die_drawing_7nm_asap7.gds.gz` and the five earlier compressed blocks in `s2/die/`. It uses KLayout and refuses any replacement with a nonzero upper-layer difference. The candidate block trials do not supply these macros.

To reproduce the independent placement check, restore the original drawing and partial GDS from `gds-die-detail` using the filenames below. Run from the knowledge repository root.

```sh
python3 engineering/gds/verify_placement.py original.gds.gz hbf_base_die_partial.gds.gz engineering/records/die-detail.json > placement-check.json
cmp placement-check.json engineering/records/die-placements.json
python3 engineering/gds/placement_map.py
```

The reference reader is specific to single placements and unit magnification in these two hash-identified files. The [figure](../../wiki/hbf-placement.svg) uses the measured positions and the channel bounds from `flow/plan/channel.json`. The reader checks reference transforms. It does not perform electrical extraction.

## Qualify the corner files

Run `python3 engineering/gds/inspect_corners.py <workspace>/stage/flow` and compare its output with [the input report](../records/conditions.json). It verifies the SHA-256 of all ten Liberty files against `kit.json`. The SS headers agree. Four FF files declare 0.77 V at 0 °C and SIMPLE declares 0.70 V at 25 °C. Treat all FF results as preliminary. Do not change the headers to force agreement. Use libraries characterized for the same conditions and repeat the measurements.

## Recheck the archived layouts and compare RTL

See the [results](../../wiki/Retiming.md) and [archive index](../records/archives/gds-20261231-pvt.json). The [recheck directory](recheck) preserves the relative paths used by the worker. Work in a fresh copy with the original kit, V10 archives and design sources. The scripts request tools from the environment and write to working directories. The offline wiki checks use the catalogs without starting EDA tools.

- Restore the [original kit](kit.json) under `stage/flow`. Use its SS files in `stage/flow/lib` and the five current FF files from `gds-pvt/lib` in `s3/ff`. Keep the original FF set under `stage/flow/ff` for the library comparison.
- [qualify.py](recheck/s3/qualify.py) reads each existing route under `stage/runs/<name>` or `s3/legacy/route-<name>`. Set `OPENROAD` to the executable. Run `python3 s3/qualify.py current rx-139-guard-p2via` in a scratch area for one pair of corners. The earlier layout inputs come from [legacy.py](recheck/s3/legacy.py). Its source catalog and content-addressed archives live under `../v10`. The stored inputs include the exact flow Tcl, ODB and SPEF hashes.
- [candidates.py](recheck/s3/candidates.py) and [portable.py](recheck/s3/portable.py) create the two generations under `stage/new`. [route4.py](recheck/stage/route4.py) generates route commands. Restore each candidate directly from its own `synth/src` and `route/run.tcl` members to inspect exact build inputs. [sensitivity.py](recheck/s3/sensitivity.py) reruns the same ODB with alternate periods.
- Restore `compare/ucie_adapter_pkg.sv`, `compare/rx.sv`, `compare/rx64.sv` and `compare/rx128.sv` from `gds-rx-compare` into `s3/compare`. Run `bash s3/compare/run.sh verilator` before `bash s3/compare/run.sh xsim`. Both use [file-backed stimuli](recheck/s3/compare/stimulus.py). [capture.sv](recheck/s3/compare/capture.sv) records the reference outputs. [rx_gls.py](recheck/s3/rx_gls.py) reads the frames for the two routed netlists and uses the original zero-delay cell models.
- [grid3.py](recheck/s3/grid3.py) sets rail voltages for the rechecked power runs. From the knowledge repository run `python3 -m tools.engineering.grid_report <restored-grid-directory> --aligned --check` to verify the current report. Omit `--aligned` for the earlier batch.
- [interface.py](recheck/s3/ecc/interface.py) compares the ECC layout with the earlier die at multiple distances from the cell boundary. Keep the die and block inventories independent.
