# V10 · Engineering history and run storage

[RTL comparison](../engineering.html#rtl/both) · [IP trace](../engineering.html#req/need/retry) · [Latest report](V10.md) · [SQL](../db/engineering_queries.sql) · [Engineering schema](../db/engineering.sql)

Start with the [RX, directory and channel results](ChannelECO.md) and [board coverage by requirement](FPGA.md). The latest campaign includes [KV-007](../runs/2026-12-31-duoq/README.md), [KV-008](../runs/2026-12-31-tagq/README.md) and [KV-009](../runs/2026-12-31-evtbnd/README.md). Use `eng_p0` filtered by `campaign='ECO5'` for the 26 new block layouts, `eng_p0_path` for timing endpoints and `eng_p0_power` for vectorless estimates. Use `eng_channel_layout` for the current partial GDS, `eng_channel_grt` for completed global trials and `eng_channel_stop` for stopped trials.

The [prior campaign](P0.md) records [KV-005](../runs/2026-12-31-tile/README.md) and [KV-006](../runs/2026-12-31-tileq/README.md). The diagnostic builds `kv260-tile` and `kv260-tileq` have different bitstreams and reference vectors. Compare `eng_latest_corner` with the first measurement before quoting historical slack. Use `eng_candidate_delta` for RTL changes and `eng_gds_delta` for same-netlist routing work.

## What makes two results comparable?

A requirement keeps its ID across changes. The physical implementation and the evidence have their own identities.

| Question | Key and evidence |
|---|---|
| What is required? | `eng_release_trace` joins ARD, SoC, subsystem, IP, Micro Architecture, verification, original decision, FPGA status and V8 retest state. Count unique IPs here. |
| What was tested? | `rtl_version` identifies the base commit, declared scope and sorted file hashes. `rtl_file` stores each SHA-256. The full source digest allows comparison across different commits. A missing file on one side can mean a different scope. |
| What was built? | `rtl_build` binds a version to block, stage, configuration and output fingerprint. `eng_build_scope` identifies requirements linked to that build. A source anchor alone gives no verification credit. |
| What happened? | `eng_attempt` preserves each replay, timestamps, outcome, log, vector hash and restoration. `eng_observation` carries selected earlier observations. `eng_coverage_point` retains zero-hit points. |
| Which layout? | `eng_route_summary` counts each routed layout once, `eng_corner` ties SS and FF to it, `eng_route_delta` compares a repair to its actual parent. `eng_original_layout` carries historical cells and macros. Avoid summing parent and child cells. |
| What changed and why? | `eng_eco` connects before and after builds. `eng_issue`, `eng_impact` and `eng_lesson_trace` describe the problem, affected requirements and proposed regression guards. |
| Who approved it? | `eng_gate` and `eng_review` show remaining checks. `eng_decision` records scope, after-build, rationale, evidence, reviewer, timestamp and waiver expiry. A waiver does not automatically approve a release. |

The two captured Git trees share the same RTL file digest. The patched directory has four five-file manifests. `onehot` is the reference, `predecode` changes the directory, `fill` changes the plane and `both` changes both. Earlier decoder and retry probe records with missing source lists retain unknown provenance. “Matches listed inputs” covers only the declared files in the last captured RTL snapshot. It does not certify equivalence, the active workstation or the entire SoC.

### Reproduce and extend the history

Run commands from the repository root. `make` rebuilds offline. `make v10 DESIGN=/path/to/design` appends changed committed RTL, refreshes V8 and V8.1 and rebuilds all outputs. Use `make v10-check DESIGN=/path/to/design` for a strict synchronization check. Capture V10 snapshots explicitly with this command when design inputs change. Review and commit the new source manifests, SQLite database, wiki and dashboards together. This command leaves the VM and board untouched.

For a new build, supply a reviewed descriptor to `python3 -m tools.engineering.ledger "$DESIGN" recipe.json --rev "$COMMIT"`. Use `--working` to fingerprint the actual edited RTL, with the base revision explicitly specified. Include all dependencies, headers, generated RTL, exact tool and library versions, defines, parameters, target and constraint hashes. Archive the patch and the complete input manifest when the tree is dirty. A digest identifies bytes but cannot restore missing source files. Reuse a record ID only for identical input.

The descriptor has fields `id`, `block`, `rtl_paths`, `requirements`, `stage`, `archive`, `member`, `artifact_sha256` and `config`. The configuration needs `tool`, `target`, `parameters` and `constraints_sha256`. The archive and member digest must already have a matching receipt. The [example descriptor](../engineering/recipe.example.json) documents the shape. Replace its example values with a real local build. A new manifest is evidence of a build only.

## Private archive

Keep large original files in private Cloud Storage in Seoul. The [catalog](../engineering/inputs/archive.json) contains relative content-addressed keys, object generations, archive sizes, server checksums and member hashes. Bucket coordinates and credentials belong in the operator environment. Public access prevention and uniform bucket-level access must both be enabled. No retention deletion rule is installed.

Prepare a clean run directory containing only authorized engineering outputs. Keep credentials, customer data, machine configuration and licensed libraries outside. Split unusually large runs by stage or corner before packaging. Use a short unique label for each package. The tool streams the archive, refuses symbolic links and validates the unpacked bytes. Writes use a generation precondition. An existing object is accepted only after checksum verification.

```sh
mkdir -p .local/archive engineering/records/archives
python3 tools/engineering/archive.py pack "$RUN_ID" "$RUN_DIR" .local/archive --bucket "$SOC_PNR_BUCKET" > .local/receipt.json &&
  cp -n .local/receipt.json "engineering/records/archives/$RUN_ID.json"
```

For local staging omit `--bucket` and keep the receipt under `.local`. Only verified remote receipts should enter Git. Review the storage class, access and retention of failed runs separately from approved releases. Preserve a generation referenced by an open issue or sign-off. Changes to deletion rules require an explicit retention decision.

## Restore one file

Set `SOC_PNR_BUCKET` to the authorized bucket URI. Run the following with a new output name. The command retrieves the recorded generation, validates all members and writes only the requested file. Transfer size is one compressed package. The catalog contains the relative path of every artifact.

```sh
python3 tools/engineering/archive.py restore engineering/inputs/archive.json route-local_both ss/routed.def recovered.def --bucket "$SOC_PNR_BUCKET"
```

For local recovery use `--cache /path/to/objects` in place of the bucket argument. To locate a trial, query `eng_trial_archive`. A filtered route report in Git may have redacted paths and different bytes from the original. Check the original against `eng_member.sha256`.

## Verification and coverage

The [stress bench](../runs/2026-12-30-cloud/fpga/compare_tb.sv) uses modeled flash responses. The same stimulus was replayed on a physical KV260 and in a zero-delay gate simulation. The manifest reports 512 seeds, each completing 64 reads. Repeating the run does not increase independent coverage.

- **V9.4** · `make v10-coverage SOURCE=/path/to/stress-sources OUTPUT=/new/workdir` checks all nine inputs against the archived hashes before instrumenting a copy. Use the five combined RTL files, both reference modules, the probe and the comparison bench from [the reproduction steps](../runs/2026-12-30-cloud/README.md#reproduction). Verilator line and branch points cover the two changed modules. Functional bins cover nine events. Assertion activation counts antecedents observed at least once, including the enabled clock of an unconditional assertion. It does not prove correctness. Keep uncovered branches visible.
- **V9.5** · `make v10-gate PROJECT=… ZONE=… WORKER=… SOURCE=/path/to/gate-inputs OUTPUT=/new/job` verifies the routed Verilog and four functional models, then replays eight 64-seed batches on a Linux Compute Engine worker with Icarus and timeout. Generate the models with the [model builder](../runs/2026-12-30-cloud/cloud/prepare_gate.py). A stopped dedicated VM is started and stopped again in cleanup. An already running VM remains running. A client or infrastructure outage may require independent state verification.
- **V9.6** · `make v10-board BOARD=… SOURCE=/path/to/package OUTPUT=/new/job` checks the bitstream, DT overlay, shell, runner, reader and vectors. A trusted SSH host entry, authorized access and the idle K26 starter image are required. The reader is compiled before touching the PL. Supply sudo interactively. The guarded script restores the starter image. A pass also requires the reference vector digest and unchanged readable boot files. Use only a board reserved for the run.
- Keep one folder per attempt. Inspect failure details locally. Store reviewed, compact receipts under `engineering/records/jobs/<unique-ID>/job.json` with `run.log` for a pass. Redact private operational data before publishing. The importer checks the known input and reference hashes and recomputes every passing vector. Keep individual Git logs under 1 MiB and use the private archive for large logs.

The first KV260 attempt (`KV-001`) failed because the board reader had not been compiled. The runner now builds the reader before loading the probe. `KV-002` passed the same workload and confirmed that the starter firmware was restored. The original failed attempt stays in the history.

The [KV-003 follow-up](../runs/2026-12-31-reset/README.md) uses the reset candidate and a new FPGA package. Select `--build kv260-reset` with the KV260 runner for that package. Omitting the option keeps the original stress build. The two packages have separate bitstream manifests.

## Change review

[Functional ECO F-01](../engineering.html#eco/F-01) reproduces two failed host retry scenarios. Both now pass. Tag eviction and concurrent callers remain open. [Physical ECO P-01](../engineering.html#eco/P-01) compares `both_timing` with `local_both` under the same 900 ps constraints. FF hold recovered and electrical violations cleared, while SS setup slack decreased by 35.773 ps. Both corners still miss setup.

Issues, ECO labels and two draft lessons are proposed records based on existing evidence. Edit [changes](../engineering/records/changes.json), [issues](../engineering/records/issues.json) and [open checks](../engineering/policies/review.json) under normal code review. There are no signed approvals. Use the [decision ledger](../engineering/records/decisions.json) for explicit reviews of a named build. Original acceptance remains separate. Promote a lesson after a reviewer confirms its trigger, preventive action and named regression.

## Power boundaries

The [routed grid analysis](Retiming.md) records separate SS and FF estimates in `eng_grid`. These columns carry explicit units in their names. Check `activity`, `seeds` and `warning` before quoting power or IR drop. The six vectorless reports carry a convergence warning.

The [power view](../engineering.html#power) links `need/ecc` to `hbf_ecc_dec.u_dec` and the archived `bch_dec` study. Five OpenSTA estimates cover ASAP7 TT at 1 GHz. Busy cases assume 0.75 words per cycle and 64 bytes per word. Register-group toggles come from RTL traffic. Wire, clock tree and glitch power are excluded. Exact voltage, temperature and netlist hash are unavailable. The estimates give no power credit for a directory, die or board.

Store the archived decoder estimates in watts. Derive pJ per completed word only when the transaction rate is positive. Do not add clock or sequential breakdowns to a total already including them. Compare power only for matched scope, workload, PVT, activity method and clock. An approved [budget](../engineering/policies/power_budgets.json) must name the context, mode, requirement, owner, evidence and limit. Missing provenance stays visible even if a number is below budget.

## Evidence retrieval for an LLM

```sh
python3 tools/context.py F-01 --full
python3 tools/context.py GC-001 --full
python3 tools/engineering/advice.py onehot --compare both
python3 tools/engineering/advice.py "power"
python3 tools/engineering/advice.py nand/N30
```

The [design review panel](../engineering.html#advice) presents curated next experiments alongside live SQL facts. Retrieval runs locally. An LLM can use the returned JSON to explain impact and suggest tests without sending design files to an external model. Check the cited scope, conditions and input differences. Suggestions and candidate links cannot grant acceptance.
