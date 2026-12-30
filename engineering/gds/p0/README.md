# P0 build inputs

These scripts document the campaign working directories. Use a fresh scratch directory for each reproduction. They expect the restored inputs and tools from the [private archive catalog](../../records/archives/gds-20261231-p0.json). The offline wiki build uses the small JSON records and never launches these jobs.

| Task | Inputs and checks |
|---|---|
| Recreate RTL | Read the build descriptor for the parent. Apply one patch to the flat parent source directory under `stage/new`. Compare each output to the descriptor's file hashes. The queue parameters are in the synthesis script and probe. |
| Route a block | Restore `synth/` and `route/` from that build's archive, plus the common kit, Liberty files and SDC. Use the archived `run.tcl` and the exact margins recorded in `completed.json`. The three Python generators document the different placement and CTS choices. Preserve the SS database for the FF run. |
| Check timing | `sensitivity.py` reads each original ODB and the corner-specific SPEF. The catalog stores each timing report separately. Match the ODB and SPEF hashes before comparing periods. |
| Assemble the die | `scan.py` and `windows.py` check the input layouts and pin specifications. `integrate.py` consumes the historical partial die and the detailed macros. `ram.py` resolves the SRAM masters using the archived LEF. `independent.py` checks the resulting GDS with gdstk. |
| Review placement | Run `python3 engineering/gds/p0/assembly_map.py` from the repository root. It uses the independent channel readback, the preserved channel transforms and the planned pin-chain rectangles. |
| Check the board | Use the separate KV-005 and KV-006 manifests and test logs. Only the board runner requires a connected device. Each probe must retain its own expected words. |

Keep the routed experiments separate from the engineering die. A comparison at a different period cannot close a target violation.
