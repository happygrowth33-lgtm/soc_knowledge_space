# Which version produced this result?

[Build history CSV](build-history.csv) · [Database](../db/soc.sqlite) · [Engineering dashboard](../engineering.html) · [Source audit](VersionAudit.md) · [Parent checkpoints](parent-runs.csv)

Use **one row per build** in `eng_build_review`. Each row carries an RTL manifest ID and a separate build digest. A build identifies the configuration and its output. Two builds can use the same RTL and produce different results. Keep the build ID with any timing, power, test or area claim.

## Decide whether to run P&R again

| What happened? | Example to look up | What to do with the result |
|---|---|---|
| A source edit changed the mapped logic | `eco13-dir-sense` versus `eco12-dir-host` | The one-hot directory required new placement and routing. The selector proof and regression results apply to the new version. The extracted setup result kept this candidate out of the die. |
| A physical change left the linked design intact | `eco12-dir-drive` versus `eco12-dir-host` | OpenROAD could start from the recorded database. The output needs its own timing and physical checks. |
| The control and restart are different | `eco12-spread-data` | Compare against `eco12-resize-data`. The actual checkpoint came from `eco11-combo-data`. Check `restart_sha256` before reuse. |
| The FPGA recipe changed | `kv260-sense` versus `kv260-sense-dsp` | The checker and design sources are identical. The first image had three DSP warnings. Only the second image went to the board. No comparable linked ASIC netlist exists for this pair. |
| The selected parent contributes a checkpoint | `eco8-rerun-branch20-banks-data` | The partial layout used the CTS checkpoint. A later global route result does not establish a fully routed parent. |

## Find the evidence

The CSV exports this view in full. In SQLite, start with a single build and its control. A SQL `NULL` or empty CSV field means a comparison or measurement is unavailable at this scope. A zero in `same_rtl` or `same_netlist` means the corresponding identifiers differ. Check the two hashes and the test scope before interpreting a change.

```sql
SELECT build, label, control, same_rtl, same_netlist, resumed_from,
       restart_stage, stage, timing_basis, setup_ps, fpga_setup_ns,
       directed_cases, directed_failures, board_jobs, die_parent_stage
FROM eng_build_review
WHERE build IN ('eco12-spread-data', 'eco12-dir-host', 'eco12-dir-drive',
                'eco13-dir-sense', 'kv260-sense-dsp', 'kv260-sense')
ORDER BY block, build
```

- **Source comparison.** `source_status` uses the [dated manifest](evidence/eco12/extended.json) where available. `same_rtl` compares two builds, independent of the checkout. Run [the impact check](ParentCI.md) again for a different checkout. Unlisted vendor files and later edits are outside this observation.
- **Physical results.** `mapped_cells`, `placed_logic` and `layout_cells` belong to different stages. `components` can include taps and fillers. Global overflow and extracted timing can appear in the same row when a block continued to detailed route. For an adapter with both stages, `setup_ps` and `hold_ps` use the extracted corners. Use `eng_parent_history` for the earlier estimate. `router_drc` and `deck_markers` come from different checks.
- **FPGA and verification.** ASIC slack uses ps. FPGA slack uses ns. A board observation belongs to its programmed build. The directory's directed and controller gate checks have separate columns. Use `eng_directory_probe` to connect an FPGA wrapper to matching ASIC sources. The board test uses modeled NAND responses. Use `eng_attempt` to read every historical outcome and its restoration receipt.
- **Die selection.** `die_parent_stage` identifies the selected checkpoint for a tracked parent build. The separately imported adapter has a version and DEF digest in `eng_candidate_parent` with no parent build ID. Upper wiring revisions are recorded in `eng_upper_revision` with per-channel counts. They do not create new RTL versions.
- **Requirements and storage.** `requirements` lists linked items for review. A link alone does not establish a pass. Use `eng_build_scope` for exact joins. The `archives` field lists receipt IDs. Join `eng_storage_link` to `eng_archive` and `eng_member` to identify the pinned generation and file hashes.
