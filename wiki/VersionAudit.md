# Does the current RTL match the layout?

[RTL comparison](../engineering.html#rtl/eco8-data) · [P&R history](ParentECO12.md) · [Rebuild procedure](ParentCI.md) · [Dated input manifest](evidence/eco12/extended.json)

**One of the three selected parent blocks differs from the working tree.** The data parent in the partial GDS uses an earlier version of `hbf_wr_pln.sv`. The read and adapter parent sources match their listed inputs. The patched read plane exercised on KV-018 is a separate implementation.

This comparison uses the local design tree at 15:43 UTC on 31 December 2026, based on commit `6dd5fdac2c6a`. The file hashes include local edits. All 28 paths in the first [ECO12 observation](evidence/eco12/worktree.json) still match the prior observation in [ECO11](evidence/eco11/worktree.json). The extended observation covers all 43 distinct RTL paths referenced by the 37 tracked version manifests at that time. These are the inputs listed for the experiments. The scan excludes unrelated source files and external technology models.

| Selected parent | Matching RTL files | Changed files | Linked netlist SHA-256 prefix | Interpretation |
|---|---:|---:|---|---|
| [ECO7 adapter](../engineering.html#rtl/eco7-adapter) | 6 / 6 | 0 | `e15d35f04fea` | The selected layout uses ECO7. The ECO12 tap, tree and hold trials use ECO11 adapter RTL. |
| [ECO8 read](../engineering.html#rtl/eco8-read) | 7 / 7 | 0 | `2aa0600f789b` | The read parent sees abstract child blocks. Its version alone cannot qualify a new directory. |
| [ECO8 data](../engineering.html#rtl/eco8-data) | 16 / 17 | 1 | `0c07ab06f9ae` | The selected scheduler hash starts with `e229dde79b8d`. The local file starts with `a470c7d3e8d3`. |

## What ran after the scheduler changed?

The [local scheduler](../engineering.html#rtl/eco11-drain) matches 17 of 17 local RTL files. Its linked netlist is `998012bea5a3…` and has 84,033 mapped cells, up from 83,727. The scheduler passed [276 write checks](RegressionECO11.md) over six seeds. The [physical reruns](ParentECO12.md) still exceed routing capacity and miss timing. Do not transfer their results to the ECO8 layout or treat the scheduler as selected.

## Which changes required a physical rerun?

| Example | RTL and netlist | Where the run started | Result |
|---|---|---|---|
| [One-hot directory](DirectoryECO13.md) | New selector RTL. The mapped hash changed from `9bf877b35e50` to `f380433113b5`. | The original slot outline and pin locations were reused. Floorplanning and every subsequent stage ran again. | 26,187 mapped cells. The worst SS setup path lost 99.037 ps at 900 ps. The candidate remains outside the die. |
| [ECO12 parent studies](ParentECO12.md) | Every recorded trial matches its own control's RTL and linked netlist. | New placement or an exact checkpoint. Check `eng_parent_rerun.start_reason` and `eng_parent_lineage.resumed_from`. | Each recipe has a separate build ID. Compare timing, congestion and cell counts against that build's control. |
| [ECO18](ChannelECO18.md) and [ECO19](ChannelECO19.md) | Same parent implementations and upper logic. | Existing routed geometry, with selected earlier pairs rerouted. | 642 insertions include 94 replacements. The net increase is 548 wires per channel. |

The one-hot directory and its FPGA wrapper bring the comparison to 39 manifests using the same 43 dated paths. Three of the directory's five source hashes match the checkout. Both `hbf_rd_dir.sv` and `hbf_rd_plane.sv` differ. The [selector proof](DirectoryECO13.md) checks one transition function. Use separate simulation and physical results to judge the rest of that build.

## What can firmware rely on?

The [KV-018](RetryECO12.md) bitstream contains the host retry patch, with plane hash `29080b582932…`. The local working tree contains `eba27e4db06a…`. The [standalone host directory](DirectoryECO12.md) also differs from the local version in `hbf_rd_dir.sv`. Its stronger-buffer rerun changes the physical implementation while preserving the host RTL and linked netlist. The controller-managed regression and host-directed tests exercise different retry modes. The published board result covers a single plane and a modeled NAND response.

[KV-019](RetryECO13.md) ran 128 retry and 384 contention cases on the new directory. Its five design files match the ASIC candidate. Two extra files define the FPGA diagnostic and wrapper. Both FPGA implementations share that version. Only the second image ran on the board. See [build history](BuildHistory.md) for the physical and hardware evidence.

## Reproduce the comparison

From the knowledge repository, the first command compares the working files with selected version manifests. The second prints a fresh, dated manifest for review. Both commands are read-only. A new scan does not silently change an earlier verdict.

```sh
python3 tools/engineering/version_audit.py /path/to/design --label eco8-data --label eco11-drain --label eco12-directory-host
python3 tools/engineering/version_audit.py /path/to/design --snapshot
```

Use the following query on [the published database](../db/soc.sqlite) to reproduce the recorded comparison without the design checkout.

```sql
SELECT label, version, matched, changed, unobserved, external, source_status,
       linked_sha256, selected_parent, parent_runs
FROM eng_parent_checkout_summary
WHERE capture = 'ECO12-full'
  AND (selected_parent = 1 OR label IN
       ('eco11-drain', 'eco11-adapter', 'eco12-host-probe', 'eco12-directory-host',
        'eco13-directory-sense'))
ORDER BY label
```

For an individual build, join `rtl_build.version` to `eng_parent_checkout_review.version`. Filter by the capture and `comparison = 'changed'` to see both SHA-256 values. Check the synthesis options and linked netlist before reusing a checkpoint. Even with matching RTL, a new placement, clock tree, constraint set or macro view requires new physical evidence for that configuration.
