# What changed after the fast-corner recheck?

[Current P0 results](P0.md) · [All layouts](gds.csv) · [Interactive results](../engineering.html#gds) · [KV260 and RTL evidence](../runs/2026-12-31-direct/README.md) · [SQL](../db/engineering_queries.sql) · [Archive catalog](../engineering/records/archives/gds-20261231-pvt.json)

**The 128-bit RX change reduced the setup deficit by 489.910 ps at the original 1,000 ps target.** It still misses setup by 177.742 ps and has eight electrical violations. The new HBF probe passed on the KV260 but lost ASIC setup margin. Keep both changes experimental.

Google Cloud in Seoul ran the timing recheck, six new OpenROAD routes, gate simulations, Vivado implementation and power analysis. The worker used 32 vCPUs during the run and returned to its stopped four-vCPU configuration. The physical KV260 test ran separately.

## What the new library changed

The original FF SIMPLE file declared 0.70 V at 25 °C while the other four files declared 0.77 V at 0 °C. We used the SIMPLE RVT NLDM 250407 characterization from OpenROAD-flow-scripts revision `e6d1da77a540ea5a06ab35155dd2dccda34c57bf`. Its 56 cell names match the former file. The table data changed. The [input comparison](../engineering/records/pvt-libraries.json) includes both hashes. The other nine libraries stayed fixed.

All five SS files specify **0.63 V at 100 °C** and all five FF files specify **0.77 V at 0 °C** in both their nominal and default operating conditions. This check compares the numeric conditions because the default names can differ. These ASAP7 results are engineering screens.

We ran 92 target-corner checks on frozen layouts. [34 routes](../engineering/records/pvt-current.json) have corner-specific parasitics. The [12 earlier routes](../engineering/records/pvt-earlier.json) originally shared one extracted SPEF between corners and still do. All 46 slow-corner results reproduced the original setup, hold and electrical counts. Five fast-corner hold results crossed zero.

| Layout | First FF hold, ps | Rechecked FF hold, ps |
|---|---:|---:|
| `gds-program-eco` | +3.208 | −3.135 |
| `gds-read_q-guard-p2via` | +1.699 | −1.499 |
| `gds-rx-139-guard-p2via` | +0.416 | −4.030 |
| `route-local_cluster` | +6.225 | −4.871 |
| `route-predecode` | +3.551 | −0.294 |

The reset probe also lost hold margin, from +9.704 to +0.063 ps. Use `eng_latest_corner` for current values and the first observations side by side. `eng_retime` points to each rerun log. `eng_gds_corner` retains the first measurements. The old FF period sweeps retain their original mixed conditions.

## Which RTL changes helped?

Each row compares two layouts of the same top at the same footprint and target period. **The repair margin changed along with RTL**, so the differences include placement and timing repair effects. The worst slack is the minimum over both corners. Cells exclude fillers and taps. Electrical counts use the higher corner count. Each short name expands to `gds-<name>-guard-p2via`.

| Change from reference | Cells | Setup before → after, ps | Hold before → after, ps | Electrical | Wire markers | Decision |
|---|---:|---:|---:|---:|---:|---|
| rx-139 → [rx128](../runs/2026-12-31-direct/rx128.patch) | 30,429 | −667.652 → −177.742 | −4.030 → +1.289 | 8 | 158 | Fix setup and electrical violations |
| rx-139 → [rx64](../runs/2026-12-31-direct/rx64.patch) | 31,132 | −667.652 → −227.858 | −4.030 → −2.058 | 0 | 190 | Both timing checks remain open |
| reset → [bank](../runs/2026-12-31-direct/bank.patch) | 30,627 | −172.827 → −353.950 | +0.063 → −2.929 | 0 | 570 | Reject after XSim mismatch |
| reset → [direct](../runs/2026-12-31-direct/direct.patch) | 30,653 | −172.827 → −425.404 | +0.063 → +8.681 | 0 | 706 | KV-004 passed, ASIC setup regressed |
| read_q → [pick](../runs/2026-12-31-direct/pick.patch) | 33,709 | −401.987 → −427.256 | −1.499 → +8.065 | 0 | 750 | Functional testing pending |
| read_q → [select](../runs/2026-12-31-direct/select.patch) | 33,668 | −401.987 → −389.629 | −1.499 → +0.924 | 0 | 668 | Verify this queue configuration separately |

### UCIe RX at 1,000 ps

The two candidates compute partial CRC parity before capture and combine the groups after capture. They hold the partials on the same enable as the payload. The interface latency stays unchanged.

Verilator and XSim compared both candidates with the frozen receiver on every cycle, including the two internal remainders. Eight distinct files drove 4,096 cycles each, covering good and damaged frames, sequence errors, cancellations, pauses and link interruptions. The initial XSim stimulus repeated a pattern. That run is in `gds-rx-compare/rejected` and contributes no credit. The accepted runs use identical files across simulators. Each routed netlist matched all 2,075 output bits on all 32,768 cycles in a zero-delay gate simulation. This is a bounded regression against the reference RTL.

The evidence links to `UCIE-HDR`, `UCIE-CANCEL`, `UCIE-CRC`, `ucie/1014` and `ucie/999_2`. It gives no FPGA or protocol compliance credit. At 1,200 ps the same RX128 layout showed +22.258 ps worst setup and +1.289 ps worst hold, with the same eight electrical violations. The [24 new period checks](../engineering/records/pvt-clock.json) leave the required clock unchanged.

### HBF at 900 ps

The first one-hot grant encoder passed Verilator and gate replay. XSim caught an XF mismatch at 530 ns. The [trace](../runs/2026-12-31-direct/first-trace.log) shows an expected tag of 05 and an observed tag of 3f. The revised encoder uses continuous assignments and an explicit FIFO input bus. The matching probe passed Verilator, XSim, post-route gate replay and [KV-004](../engineering/records/jobs/KV-004/job.json) on the KV260. At 100 MHz Vivado reported +3.548 ns setup and +0.019 ns hold. The board matched all 512 seed responses and completed 32,768 reads. The original starter firmware was restored.

Only the diagnostic probe with `NP_Q=LAT_Q=0` ran on the board. The two scenarios cover `need/retry` and `nand/N29`. The two component checks cover `need/read_status` and `NAND-BW-02`. Across all probes, [nine distinct requirements](FPGA.md) have hardware evidence. The two `hbf_rd_dir` candidates have `NP_Q=LAT_Q=1` and require their own tests.

## Power and physical limits

These [block estimates](../engineering/records/pvt-grid.json) use eight zero-delay gate seeds normalized to 900 ps and static strap sources. Both probes fail ASIC setup there. The values describe a modeled workload without a validated operating point. The estimates exclude the rest of the die.

| Probe | SS, mW | FF, mW | SS VDD / VSS drop, mV | FF VDD / VSS drop, mV |
|---|---:|---:|---:|---:|
| reset | 8.988 | 14.792 | 0.750 / 0.801 | 1.040 / 1.100 |
| direct | 8.931 | 14.697 | 0.758 / 0.801 | 1.030 / 1.070 |

`eng_grid` has eight activity-based and six vectorless rows. All six vectorless estimates carry the STA-2402 convergence warning. `eng_grid_history` preserves the previous supply settings. No power budget has been approved.

Across 40 new routes and 12 earlier DEF exports, all 52 layouts passed the connectivity screen and had zero router DRC violations. All 52 have independent geometry markers. Only 16 layouts from two tops, `hbf_rd_plane` and `ucie_adapter_lsm`, met target setup and hold. No layout has signoff approval.

The [partial HBF die](Closure.md) still contains 160 detailed placements across 16 channels. An [independent boundary comparison](../engineering/records/ecc-boundary.json) found changes on M4, V4 and M5 within 48 nm of the ECC outline. The 64 ECC positions retain their earlier views. The six new layouts are separate experiments. Channel routing, missing interfaces and full-die verification remain open.

## Retrieve the evidence

The private Seoul archive contains 1,381 new files in 16 packages, totaling 1,063,233,896 compressed bytes. A restore from GCS reproduced the RX128 layout byte for byte. The [catalog](../engineering/records/archives/gds-20261231-pvt.json) SHA-256 is `7c3043f6d54a5c7f9c5492f4d8d5f9e0f63ee9fb06f9dadb4f941432c0c633ad`. See the [restore guide](Engineering.md#restore-one-file) for credentials and bucket configuration.

```sh
python3 tools/context.py UCIE-CRC --full
python3 tools/context.py K26-DIRECT --full
catalog=engineering/records/archives/gds-20261231-pvt.json
python3 tools/engineering/archive.py restore "$catalog" gds-rx128-guard-p2via layout/ucie_adapter_rx.gds rx128.gds --bucket "$SOC_PNR_BUCKET"
python3 tools/engineering/archive.py restore "$catalog" gds-pvt sta/rx-139-guard-p2via/ff/hold.rpt rx139-hold.rpt --bucket "$SOC_PNR_BUCKET"
```

Use `eng_candidate_delta` for these RTL changes. The 21 same-netlist experiments remain in `eng_gds_delta`. Search by exact build or digest and filter the returned requirement context to the selected version. [Reproduction notes](../engineering/gds/README.md) describe the scripts and inputs.
