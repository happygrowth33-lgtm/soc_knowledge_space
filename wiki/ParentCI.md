# Which parent builds need a fresh run?

[Parent P&R history](ParentECO11.md) · [Builds and checkpoints](parent-runs.csv) · [Workflow](../.github/workflows/parent-impact.yml) · [Impact checker](../tools/engineering/parent_ci.py)

The check tells a designer which existing build IDs and requirement links to inspect before reusing a placement. It never runs synthesis, P&R, FPGA programming or cloud commands. It leaves the published verification and release decisions intact.

## What CI observes

A pull request or main push touching the engineering records, database, evidence, parent tests or checker runs the read-only workflow. It checks out the proposed knowledge tree and the earlier knowledge database and RTL excerpts. The runner compares the design snapshots recorded in the two databases and the SystemVerilog excerpts in `engineering/gds`. A design change affects only parent manifests that used the old path and digest. Excerpts are matched to manifest paths by filename and original SHA-256. Different contents under the same filename stay separate. For example, changing the ECO8 fill affects the ECO8 read and ECO9 reset versions. The segmented ECO9 lanes version has a different fill digest.

The GitHub job summary records the affected versions, changed and missing inputs, linked requirement IDs, historical builds, partial-GDS inputs and conditional rebuild order. A recorded release change can coexist with valid historical results. CI surfaces that change for review and fails if the evidence or published tables disagree. A manual workflow run without an earlier commit validates the current evidence only.

The workflow reads this knowledge repository alone. A design edit reaches the comparison after its snapshot has been imported and published. Newly introduced files without an earlier parent association, changes to unlisted child implementations and private working copies require separate review. A missing source is an unresolved input.

## Compare a working design now

Run these commands in the knowledge repository. Use Python 3.11 or newer with the standard library.

```sh
python3 tools/engineering/parent_ci.py --design /path/to/design \
    --label eco8-read --label eco8-data
python3 tools/engineering/parent_ci.py --design /path/to/design \
    --label eco8-read --netlist eco8-read=/path/to/linked/locked.v
```

Without `--label`, the checker selects versions recorded in the candidate GDS table. The optional netlist must be the newly linked parent netlist corresponding to the indicated version and checkout. The checker compares its bytes and cannot establish how it was produced. A raw intermediate mapping, an exported DEF or a routed netlist belongs to another stage.

| Result | Action |
|---|---|
| Listed RTL matches | Review the external declarations, child abstracts, synthesis recipe, floorplan, constraints, libraries and tool options separately. |
| Missing inputs | Locate the missing files. Keep the parent review open. |
| Simulate and resynthesize | A listed RTL file changed. Check `conditional_rebuild` and compare the newly linked netlist before spending P&R resources. |
| No detected netlist change | Review changed RTL and rerun its functional checks. Reuse still depends on compatible physical inputs. |
| New placement required | Follow `rebuild` in order. Recreate the listed stages from fresh checkpoints for the new netlist. |
| Rebuild external layout | This version uses a separately supplied layout. Ask its physical owner to refresh the routed artifact. |

`affected_builds` lists historical observations tied to the inputs. When a parent feeds the partial GDS, the rebuild order includes just the selected build and the earlier steps needed to reproduce it. Other experiments list all recorded alternatives. For an ECO8 read netlist change, first recreate `eco8-rerun-banks-read`. Use its **new** placed checkpoint for `eco8-rerun-branch20-banks-read`. Record new run identifiers and preserve the old observations. The linked requirements indicate review scope only.

The command prints JSON on standard output and verification diagnostics on standard error. Design comparison returns 1 on changed or missing RTL or a different linked netlist. A successfully checked working set returns 0. Invalid arguments, missing evidence or inconsistent stored data require correction before use.

## Reproduce the offline checks

```sh
python3 tools/engineering/parent_ci.py --baseline /path/to/previous/knowledge
python3 tools/status.py check
python3 -Werror -m unittest discover -s tests -p 'test_parent*.py'
```

The checker reimports evidence into an in-memory SQLite database and compares its parent, archive, version, build, requirement, board and candidate-layout records against the published tables. The repository status check validates generated pages and the source digest. Archive checks use the published receipts. Restoring an object from the private bucket and verifying its full bytes is a separate operation.
