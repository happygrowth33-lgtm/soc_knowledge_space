# NAND bandwidth

`SS-SUPPLY` · [Guide](../guide.md) · [Design status](../../index.html)

Compare the limits of planes, logical units, the scheduler and the bus with measured throughput.

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → SS-SUPPLY · [Open this subsystem](../../index.html#arch/SS-SUPPLY)

## Sources and test procedure

[HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [hbf_read.md L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L19) · [npu_hbf_design.md L9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md#L9)

**Test setup** · Sweep independent planes, read time and bus stalls for 4 KiB pages. Compare the analytic ceiling with completed bytes during the same window on all channels.

**Pass criterion** · The ideal calculation yields 94 planes at 2 µs and 141 at 3 µs. Flag the infeasible 128-plane case at 3 µs. Only an actual simultaneous run can close the bandwidth target.

**Save for review** · Plane activity, stall breakdown, per-channel payload counters and the assumptions used in the calculation

Example · [NAND-BW-01](IP-NAND-BW-01.md) → [Test planned](V-NAND-BW-01.md) → [model](PNR-model.md) · Not applicable / [hbf_rd_core](PNR-hbf_rd_core.md) · Not run (previously clock tree) · review needed

## Proposed tests · 4 requirements

1 blocked · 3 planned

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [NAND-BW-01](IP-NAND-BW-01.md) | [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) | For 192 GB/s with 4 KiB pages, a 2 µs read needs at least 94 independent planes. At 3 µs it needs 141. A channel with 128 planes falls short in the second case. | [Test planned](V-NAND-BW-01.md) | [model](PNR-model.md) · Not applicable<br>[hbf_rd_core](PNR-hbf_rd_core.md) · Not run (previously clock tree) · review needed |
| [NAND-BW-02](IP-NAND-BW-02.md) | [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) | Stall one logical unit. Check that another unit can make progress while shared buses, buffers and busy planes have only one owner. | [Test planned](V-NAND-BW-02.md) | [hbf_cmd](PNR-hbf_cmd.md) · Not run (previously block accepted)<br>[hbf_dat](PNR-hbf_dat.md) · Not run (previously clock tree) · review needed<br>[hbf_rd_dir](PNR-hbf_rd_dir.md) · Not run (previously block accepted) · review needed |
| [NAND-BW-03](IP-NAND-BW-03.md) | [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [SG3 project model](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/hbf_sg3_plan.md) | Count useful completed bytes over the same interval. Each channel must sustain 192 GB/s for a total of 3,072 GB/s. Exclude retries, headers and padding. | [Blocked](V-NAND-BW-03.md) | [hbf_base_die_ch](PNR-hbf_base_die_ch.md) · Not run (previously clock tree) · review needed<br>[hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Not run (previously block accepted)<br>[system](PNR-system.md) · External review |
| [NAND-BW-04](IP-NAND-BW-04.md) | [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) | Verify the advertised stack height and link speed for each grade. The three peak targets are 384, 1,536 and 3,072 GB/s per stack. | [Test planned](V-NAND-BW-04.md) | [hbf_mgt](PNR-hbf_mgt.md) · Not run (previously block accepted)<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Not run (previously block accepted) |

## Read directory evidence

Open a verification record to see what each test covers. Shared tests appear under each related requirement.

| Requirement | Verification | Test logs |
| --- | --- | --- |
| [NAND-BW-02](IP-NAND-BW-02.md) | [Checks and limits](V-NAND-BW-02.md) | [CLOUD-BOARD](../../runs/2026-12-30-cloud/fpga/board.log) · [CLOUD-BUILD](../../runs/2026-12-30-cloud/fpga/route.rpt) · [CLOUD-XSIM](../../runs/2026-12-30-cloud/sim/xsim.log) · [CLOUD-PREDECODE](../../runs/2026-12-30-cloud/sim/xsim_predecode.log) · [CLOUD-FILL](../../runs/2026-12-30-cloud/sim/xsim_fill.log) · [CLOUD-RTL](../../runs/2026-12-30-cloud/sim/verilator.log) · [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · [CLOUD-GL-PREDECODE](../../runs/2026-12-30-cloud/sim/predecode_gate.log) · [CLOUD-GL-FILL](../../runs/2026-12-30-cloud/sim/fill_gate.log) · [CLOUD-GL-BOTH](../../runs/2026-12-30-cloud/sim/both_gate.log) · [CLOUD-GL-BOTH-TIMING](../../runs/2026-12-30-cloud/sim/both_timing_gate.log) · [CLOUD-GL-BOTH-CLUSTER](../../runs/2026-12-30-cloud/sim/both_cluster_gate.log) · [CLOUD-GL-FILL-TIMING](../../runs/2026-12-30-cloud/sim/fill_timing_gate.log) · [CLOUD-GL-PRE-TIMING](../../runs/2026-12-30-cloud/sim/pre_timing_gate.log) · [CLOUD-GL-ONEHOT-TIMING](../../runs/2026-12-30-cloud/sim/onehot_timing_gate.log) · [CLOUD-GL-LOCAL-CLUSTER](../../runs/2026-12-30-cloud/sim/local_cluster_gate.log) · [CLOUD-GL-LOCAL-FILL](../../runs/2026-12-30-cloud/sim/local_fill_gate.log) · [CLOUD-GL-LOCAL-BOTH](../../runs/2026-12-30-cloud/sim/local_both_gate.log) · [CLOUD-GL-LOCAL-PRE](../../runs/2026-12-30-cloud/sim/local_pre_gate.log) · [DIR-XSIM](../../runs/2026-12-30-directory/sim/xsim.log) · [DIR-RTL](../../runs/2026-12-30-directory/sim/verilator.log) · [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · [DIR-FPGA](../../runs/2026-12-30-directory/fpga/route.rpt) · [DIR-KV260](../../runs/2026-12-30-directory/fpga/board.log) · [DIR-ONEHOT](../../runs/2026-12-30-directory/sim/onehot_gate.log) · [DIR-ECO](../../runs/2026-12-30-directory/sim/eco_gate.log) · [DIR-FOCUS](../../runs/2026-12-30-directory/sim/focus_gate.log) |

[Experiments and limitations](../retests.md#read-directory-experiments) · [Directory timing](PNR-hbf_rd_dir.md)

## 설계 기록 · NAND 병렬성과 유효 공급량

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-08](ARD-08.md) → [SOC-08](SOC-08.md) → SS-SUPPLY

스케줄러·플레인·LUN·버스 한계와 실측 대역폭을 분리해 산정하고 채널 동시성을 확인한다.

4건 · 시험 예정 3 · 차단 1

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [NAND-BW-01](IP-NAND-BW-01.md) | 플레인 공급량 하한 | unassessed | [시험 예정](V-NAND-BW-01.md) | [model · not_applicable](PNR-model.md) / [hbf_rd_core · not_run](PNR-hbf_rd_core.md) |
| [NAND-BW-02](IP-NAND-BW-02.md) | 다중 플레인·LUN 중첩 | unassessed | [시험 예정](V-NAND-BW-02.md) | [hbf_cmd · not_run](PNR-hbf_cmd.md) / [hbf_dat · not_run](PNR-hbf_dat.md) / [hbf_rd_dir · not_run](PNR-hbf_rd_dir.md) |
| [NAND-BW-03](IP-NAND-BW-03.md) | 전 채널 SG3 유효 대역폭 | unassessed | [차단](V-NAND-BW-03.md) | [hbf_base_die_ch · not_run](PNR-hbf_base_die_ch.md) / [hbf_base_die_fdi · not_run](PNR-hbf_base_die_fdi.md) / [system · external](PNR-system.md) |
| [NAND-BW-04](IP-NAND-BW-04.md) | 속도 등급과 스택 구성 | unassessed | [시험 예정](V-NAND-BW-04.md) | [hbf_mgt · not_run](PNR-hbf_mgt.md) / [hbf_link_dev · not_run](PNR-hbf_link_dev.md) |
