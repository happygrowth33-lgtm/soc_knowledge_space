# ECO7 source guide

[Results and test limits](../../../wiki/DirectoryECO.md) · [Input and hardware catalog](../../records/archives/gds-20261231-eco7-board.json)

The patches apply to the directory source under `synth/src` in `gds-tileq-base`. The letter q denotes the queued test configuration. For each patch, build once with `NP_Q=LAT_Q=1` and once with both parameters set to zero. The other parameters and the frozen comparison are recorded alongside each run.

- `dir.py` creates the four isolated DUTs and their comparison testbenches. The unchanged reference modules and individual simulator logs are members of `gds-eco7-sim`.
- `setup.sh` and `go.sh` use the earlier Seoul workspace, the ASAP7 kit, OpenROAD and Vivado 2022.2. The testbench is compiled separately for each queue setting. Use `replay.py` only with the matching vector list.
- `synth.py` reads the three level-2 RTL designs. `fixed.py` checks all twelve read-child parameter sets before removing the fixed parameter syntax for the gate reader. The logic, nets and pin lists stay intact.
- `ports.py` measures signal metal from the original read children. It assigns the remaining M5 stripes from their spacing and labeled polarity. `models.py` checks the parent interface and binds the planned location of each macro. Apply the M7 power order in the archived `macro/common/pdn.tcl`. The lower-x stripe of each pair is VDD.
- `parent.tcl` builds the initial floorplan. The archived model package contains the generated views and exact input files. These scripts assume the project workspace layout and the private materials. Use the [restoration procedure](../../../wiki/Engineering.md#restore-one-file) to recover an individual input.
