# Read directory timing and channel integration

[ECO7 partial GDS](IntegrationECO7.md) · [FPGA coverage](FPGA.md) · [Previous block and channel results](ChannelECO.md) · [Source changes](../engineering/gds/eco7/README.md) · [Private archive index](../engineering/records/archives/gds-20261231-eco7-board.json)

## What changed

The earlier directory registered the selected plane and sent its row and retry level through a wide mux after the register. The new designs capture all three grant payloads at the same edge as the tag. While a valid offer stalls, the tag and data stay together. No interface cycle was added. The `pick` version computes a separate one-hot winner for the payload from a copy of the round-robin cursor. The queue retains priority over bypass on transfers. The `cap` version decodes the existing winner.

This change relies on a valid offer owning its plane entry. The comparisons check the control signals on every active cycle and payloads while valid. Idle payload bits may differ. These runs are directed regressions, not an exhaustive equivalence proof.

## Measured KV260 results

| Run | RTL | Queue parameters | Setup / hold at 100 MHz | Board cycles | Modeled reads |
|---|---|---|---|---:|---:|
| [KV-010](../runs/2026-12-31-capq/README.md) | [capq](../engineering/gds/eco7/capq.patch) | Both 1 | +3.211 / +0.019 ns | 170,769 | 32,768 |
| [KV-011](../runs/2026-12-31-pick0/README.md) | [pick0](../engineering/gds/eco7/pick0.patch) | Both 0 | +2.049 / +0.024 ns | 169,677 | 32,768 |
| [KV-012](../runs/2026-12-31-sliceq/README.md) | [sliceq](../engineering/gds/eco7/sliceq.patch) | Both 1 | +2.988 / +0.016 ns | 170,769 | 32,768 |
| [KV-013](../runs/2026-12-31-slice0/README.md) | [slice0](../engineering/gds/eco7/slice0.patch) | Both 0 | +2.775 / +0.016 ns | 169,677 | 32,768 |

The [slice builds](../engineering/records/archives/gds-20261231-eco7-slices.json) register the choices in groups of eight before combining their outputs. A [dedicated state bit](../engineering/gds/eco7/plane.patch) reports when a plane is full. Both FPGA runs restored the starter image and checked the boot setting.

The two queue parameters are `NP_Q` and `LAT_Q`. All six combinations of design and queue mode passed 512 seeds each in Verilator and XSim. The queued configuration matched the frozen `tileq` trace. The direct configuration matched `tile`. Each board image has its own bitstream and one physical run. The four requirement links are `need/retry`, `nand/N29`, `NAND-BW-02` and `need/read_status`. These repeat earlier coverage on new RTL versions. The test uses modeled flash and checks the directory's response to forced retry. It does not measure flash read voltages or sustained throughput.

## What fits inside the read core

The read core needs an 86.4 µm square with both queue parameters set to zero. Only `slice0-fit` among these completed layouts uses all 396 original pin locations and routes signals from M2 through M5. KLayout also matched all 64 M5 supply stripes by polarity. The extracted block meets the sampled timing and electrical checks at 3,000 ps. Its 900 ps target remains open. A replacement still needs a characterized parent timing model, an integrated simulation and physical verification.

## Six routed layouts at 900 ps

Each post-route netlist passed all 512 seeds and 32,768 modeled reads. The gate tests check logic without back-annotated path delays. The table shows the worst setup and hold across SS and FF after extraction. The last column shows the shortest period among eleven samples that passed both timing checks and the slew and capacitance checks at both corners.

| Build | Functional cells | Setup (ps) | Hold (ps) | Electrical violations | Wire markers | First sampled pass (ps) |
|---|---:|---:|---:|---:|---:|---:|
| [capq-base](../engineering.html#build/gds-capq-base) | 32,756 | −371.031 | +11.303 | 0 | 866 | 2,500 |
| [pickq-base](../engineering.html#build/gds-pickq-base) | 32,693 | −367.798 | −4.778 | 0 | 778 | None |
| [sliceq-base](../engineering.html#build/gds-sliceq-base) | 33,905 | −369.160 | +4.063 | 0 | 310 | 2,250 |
| [cap0-core](../engineering.html#build/gds-cap0-core) | 31,871 | −690.369 | −0.093 | 9 | 1,110 | None |
| [pick0-core](../engineering.html#build/gds-pick0-core) | 31,850 | −768.904 | +0.086 | 11 | 1,076 | None |
| [slice0-fit](../engineering.html#build/gds-slice0-fit) | 33,078 | −706.464 | +9.666 | 0 | 112 | 3,000 |

Among the 96 µm queued designs that preserve hold, `sliceq-base` improves setup slack by 40.833 ps over `tileq-base` (−409.993 ps). The two 86.4 µm core trials with automatic pins use M2 through M7. They cannot be dropped into the measured slot. The comparison view excludes changes of outline. Physical markers remain on all six layouts, even where the router reported zero violations.

The two additional locked-pin runs stopped with 28,016 and 32,668 violations at their last completed iterations. They are excluded from layout counts. For the completed locked-pin run, the archived Tcl applies 30 ps of hold margin after global routing. The generator summary retained the 25 ps default. Both values are preserved in the build record.

[Clock checks](../engineering/records/eco7-clock.json) · [Layout, gate test and report archive](../engineering/records/archives/gds-20261231-eco7-directory.json) · [Power and timing dashboard](../engineering.html#gds)

```sql
SELECT build, board_job, replay, non_fill_tap, worst_setup_ps, worst_hold_ps,
       first_screen_ps, round(ss_mw,2), round(ff_mw,2), wire_markers
FROM eng_p0 WHERE campaign='ECO7' ORDER BY build;
```

## Level 2 synthesis

| Parent | Mapped standard cells | Signal pins | SRAM placements | Other macro instances |
|---|---:|---:|---:|---:|
| UCIe adapter wrapper | 62,367 | 8,631 | 16 | 0 |
| HBF read core | 61,679 | 6,827 | 44 | 12 |
| HBF data block | 82,394 | 4,421 | 11 | 0 |

The parent netlists match all 19,879 signal names and directions in the revised channel plan. These cell counts precede buffering and clock insertion. The read core uses four copies each of the port, directory and ECC decoder. Their signal rectangles come from the existing GDS files. Their timing uses planning models. The 71 memory instances use the project LEF and Liberty views and still need physical device layouts.

The wrapper uses the `evtbnd` receiver source. Synthesis remaps the logic inside the wrapper. Its results cannot inherit the standalone receiver's extracted timing. The [interface records](../engineering/records/eco7-models.json) identify the source netlists and the physical pin maps. The previous 16-channel GDS remains the comparison point.
