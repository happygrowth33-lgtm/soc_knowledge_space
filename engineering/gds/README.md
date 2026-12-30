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
