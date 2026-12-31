# ECO7 source guide

[Results and test limits](../../../wiki/DirectoryECO.md) · [Input and hardware catalog](../../records/archives/gds-20261231-eco7-board.json)

The patches apply to the directory source under `synth/src` in `gds-tileq-base`. The letter q denotes the queued test configuration. For each patch, build once with `NP_Q=LAT_Q=1` and once with both parameters set to zero. The other parameters and the frozen comparison are recorded alongside each run.

- `dir.py` creates the four isolated DUTs and their comparison testbenches. The unchanged reference modules and individual simulator logs are members of `gds-eco7-sim`.
- `setup.sh` and `go.sh` use the earlier Seoul workspace, the ASAP7 kit, OpenROAD and Vivado 2022.2. The testbench is compiled separately for each queue setting. Use `replay.py` only with the matching vector list.
- `synth.py` reads the three level-2 RTL designs. `fixed.py` checks all twelve read-child parameter sets before removing the fixed parameter syntax for the gate reader. The logic, nets and pin lists stay intact.
- `ports.py` measures signal metal from the original read children. It assigns the remaining M5 stripes from their spacing and labeled polarity. `models.py` checks the parent interface and binds the planned location of each macro. Apply the M7 power order in the archived `macro/common/pdn.tcl`. The lower-x stripe of each pair is VDD.
- `parent.tcl` builds the initial floorplan. The archived model package contains the generated views and exact input files. These scripts assume the project workspace layout and the private materials. Use the [restoration procedure](../../../wiki/Engineering.md#restore-one-file) to recover an individual input.

## Assembled revision

[Channel and parent evidence](../../../wiki/IntegrationECO7.md) · [Private parent archives](../../records/archives/gds-20261231-eco7-parents.json)

1. The slice designs use both the directory patch for the queue mode and `plane.patch`. The independent simulator inputs are in `gds-eco7-slices`. The hardware recipes retain their separate top-level wrapper and board build IDs.
2. `fit.py` reconstructs the measured pin commands and writes the routed recipe. For `slice0-fit`, use the archived `route/run.tcl` in the corresponding layout package. It requests 30 ps of hold margin after global routing. The earlier generator default of 25 ps appears in `completed.json`. The database preserves the distinction. `clockmerge.py` reads the completed route logs across both period sets.
3. Start from the parent floorplan and placed ODB files. For the published adapter, use the repaired checkpoint from `gds-eco7-trials` before the failed timing pass. The adapter uses the subsequent clock and routing run in `gds-eco7-final`. The data block uses the repaired CTS checkpoint in `gds-eco7-repair`. The read core uses the row projection in `seat.py` and `seat.tcl`, with the placed and CTS checkpoints in `gds-eco7-read`. Use `drive.tcl` for the repaired views and `units.tcl` for the checked timing reruns. The original parent scripts include provisional unit ordering and are retained for provenance.
4. `layer.py` imports the final adapter DEF and the two CTS DEFs. The read parent layout stores its own cells and memory abstracts. `join.py` resolves the twelve earlier children and replaces the shared directory master after matching the measured signal and power pins. `readback.py` uses a second reader. `touch.py` checks wire endpoints and `results.py` ties the reports to archive members. All scripts use the run workspace layout under `build/gds_v10` and require the named source artifacts.
5. Use the archive selector in the offline dashboard to recover the final stream directly. Run `make all` in the knowledge repository to rebuild and test the records without restoring GDS or the large router logs.
