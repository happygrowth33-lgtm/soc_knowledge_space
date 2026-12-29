# Keep NAND fast and reliable over time

`ARD-08` · [Guide](../guide.md) · [Design status](../../index.html)

Measure how much data the flash can supply after retries, maintenance and thermal limits. Check how wear changes the result.

SoC requirement · [SOC-08](SOC-08.md)

## How much bandwidth can the NAND sustain after heat, retries and wear?

The link can reach its peak rate only while the flash can supply valid pages. Cell read time, retries, maintenance and cooling all reduce useful throughput.

**Source references** · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118) · [npu_hbf_design.md L9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md#L9) · [npu_hbf_design.md L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md#L10)

### Operating conditions

At 192 GB/s and 4,096 bytes per page, the ideal lower bound is ceil(rate × read time ÷ page size). A 2 µs read needs 94 planes. A 3 µs read needs 141. The project assumes 128 independently active planes per channel and 2 µs per read.

### What must pass

Measure verified payload across all channels with ECC, correction retries, mapping maintenance and throttling enabled. Record the cold peak, time to first throttle and steady-state throughput separately. Check data integrity, spare capacity and recovery throughout the run.

### Firmware responsibilities

Sample TEMP, TMON, correction counts, retry levels, read limits, erase counts and spare usage against the same time base as throughput. Keep clean and aged media results separate.

### What remains open

At 3 µs the ideal 128-plane ceiling is only 174.76 GB/s per channel. The design’s thermal study also projects about 0.6 TB/s per stack over hours at 8 pJ/bit. Both figures are estimates. Set the product floor only after measuring actual devices and cooling.

## From the SoC to the physical blocks

12 requirements across 3 subsystems · 4 blocked · 1 if selected · 7 planned

**Blocked reviews** · [NAND-BW-03](V-NAND-BW-03.md) · [NAND-ECC-03](V-NAND-ECC-03.md) · [NAND-LIFE-01](V-NAND-LIFE-01.md) · [NAND-LIFE-03](V-NAND-LIFE-03.md)

Each subsystem has one example below. Open it for its full IP list, test evidence and layout history.

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-SUPPLY · NAND bandwidth](SS-SUPPLY.md) | [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [hbf_read.md L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L19) · [npu_hbf_design.md L9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md#L9) | [NAND-BW-01](IP-NAND-BW-01.md) | The ideal calculation yields 94 planes at 2 µs and 141 at 3 µs. Flag the infeasible 128-plane case at 3 µs. Only an actual simultaneous run can close the bandwidth target. | [Test planned](V-NAND-BW-01.md) | [model](PNR-model.md) · Not applicable<br>[hbf_rd_core](PNR-hbf_rd_core.md) · Not run (previously clock tree) · review needed |
| [SS-MARGIN · Read recovery](SS-MARGIN.md) | [HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59) · [hbf_read.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L38) · [hbf_read.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L77) | [NAND-ECC-03](IP-NAND-ECC-03.md) | A 4 KiB page needs 512 ECC bytes under the chosen code, plus metadata. Reject an undersized layout. Never mix page generations or report a false loss after relocation. | [Blocked](V-NAND-ECC-03.md) | [hbf_rd_dir](PNR-hbf_rd_dir.md) · Not run (previously block accepted) · review needed<br>[hbf_wr_dir](PNR-hbf_wr_dir.md) · Not run (previously block accepted) · review needed<br>[hbf_dat](PNR-hbf_dat.md) · Not run (previously clock tree) · review needed |
| [SS-LIFE · Device lifetime](SS-LIFE.md) | [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118) · [npu_hbf_design.md L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md#L10) | [NAND-LIFE-03](IP-NAND-LIFE-03.md) | Data and counters remain consistent through refresh and restart. Report steady-state throughput and error distribution. Qualification stays open until the supplier limits and cooling envelope are agreed. | [Blocked](V-NAND-LIFE-03.md) | [hbf_mgt](PNR-hbf_mgt.md) · Not run (previously block accepted)<br>[package](PNR-package.md) · External review |

### All physical targets

An IP can use several targets. The recorded stage applies to the reviewed block configuration. Open a target for the original report or the scope of its separate review.

| Target | Place and route | Linked IPs | Reason to review again |
| --- | --- | --- | --- |
| [media](PNR-media.md) | External review | 2 | — |
| [missing](PNR-missing.md) | Unassigned | 1 | — |
| [model](PNR-model.md) | Not applicable | 1 | — |
| [package](PNR-package.md) | External review | 1 | — |
| [software](PNR-software.md) | Not applicable | 2 | — |
| [system](PNR-system.md) | External review | 1 | — |
| [hbf_base_die_ch](PNR-hbf_base_die_ch.md) | Not run (previously clock tree) | 1 | Repeat the integration test after changes to the read and write paths. |
| [hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) | Not run (previously block accepted) | 1 | — |
| [hbf_blk](PNR-hbf_blk.md) | Not run (previously block accepted) | 2 | — |
| [hbf_boot](PNR-hbf_boot.md) | Not run (previously block accepted) | 1 | — |
| [hbf_cmd](PNR-hbf_cmd.md) | Not run (previously block accepted) | 1 | — |
| [hbf_dat](PNR-hbf_dat.md) | Not run (previously clock tree) | 3 | The write plane now handles ownership and preemption differently. |
| [hbf_ecc_dec](PNR-hbf_ecc_dec.md) | Not run (previously block accepted) | 2 | — |
| [hbf_link_dev](PNR-hbf_link_dev.md) | Not run (previously block accepted) | 1 | — |
| [hbf_mgt](PNR-hbf_mgt.md) | Not run (previously block accepted) | 5 | — |
| [hbf_rd_core](PNR-hbf_rd_core.md) | Not run (previously clock tree) | 1 | Check timing again for the read directory. |
| [hbf_rd_dir](PNR-hbf_rd_dir.md) | Not run (previously block accepted) | 2 | The read plane now handles retries and read ownership differently. |
| [hbf_rd_port](PNR-hbf_rd_port.md) | Not run (previously block accepted) | 1 | — |
| [hbf_wr_ctl](PNR-hbf_wr_ctl.md) | Not run (previously block accepted) | 1 | Check the write directory connections and timing. |
| [hbf_wr_dir](PNR-hbf_wr_dir.md) | Not run (previously block accepted) | 1 | The signal that confirms a mapping update has changed. |

Related goals · [ARD-01](ARD-01.md) · [ARD-03](ARD-03.md) · [ARD-06](ARD-06.md) · [ARD-07](ARD-07.md)

[All architecture goals](../ARD.md) · [Dashboard](../../index.html#arch/ARD-08)

## 29 December engineering tests

These results cover the stated scenarios. The original review counts remain above.

| Check | Retest | What ran |
| --- | --- | --- |
| [NAND-ECC-03](V-NAND-ECC-03.md) | Partial | The controller restarted two failed host retries after a matching invalidation. A neighbour write and a different block left the requested retry level unchanged. |

[Open the run report](../../runs/2026-12-29-retry/README.md) · [All follow-ups](../retests.md)

## Read directory evidence

Open a verification record to see what each test covers. Shared tests appear under each related requirement.

| Requirement | Verification | Test logs |
| --- | --- | --- |
| [NAND-BW-02](IP-NAND-BW-02.md) | [Checks and limits](V-NAND-BW-02.md) | [CLOUD-BOARD](../../runs/2026-12-30-cloud/fpga/board.log) · [CLOUD-BUILD](../../runs/2026-12-30-cloud/fpga/route.rpt) · [CLOUD-XSIM](../../runs/2026-12-30-cloud/sim/xsim.log) · [CLOUD-PREDECODE](../../runs/2026-12-30-cloud/sim/xsim_predecode.log) · [CLOUD-FILL](../../runs/2026-12-30-cloud/sim/xsim_fill.log) · [CLOUD-RTL](../../runs/2026-12-30-cloud/sim/verilator.log) · [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · [CLOUD-GL-PREDECODE](../../runs/2026-12-30-cloud/sim/predecode_gate.log) · [CLOUD-GL-FILL](../../runs/2026-12-30-cloud/sim/fill_gate.log) · [CLOUD-GL-BOTH](../../runs/2026-12-30-cloud/sim/both_gate.log) · [CLOUD-GL-BOTH-TIMING](../../runs/2026-12-30-cloud/sim/both_timing_gate.log) · [CLOUD-GL-BOTH-CLUSTER](../../runs/2026-12-30-cloud/sim/both_cluster_gate.log) · [CLOUD-GL-FILL-TIMING](../../runs/2026-12-30-cloud/sim/fill_timing_gate.log) · [CLOUD-GL-PRE-TIMING](../../runs/2026-12-30-cloud/sim/pre_timing_gate.log) · [CLOUD-GL-ONEHOT-TIMING](../../runs/2026-12-30-cloud/sim/onehot_timing_gate.log) · [CLOUD-GL-LOCAL-CLUSTER](../../runs/2026-12-30-cloud/sim/local_cluster_gate.log) · [CLOUD-GL-LOCAL-FILL](../../runs/2026-12-30-cloud/sim/local_fill_gate.log) · [CLOUD-GL-LOCAL-BOTH](../../runs/2026-12-30-cloud/sim/local_both_gate.log) · [CLOUD-GL-LOCAL-PRE](../../runs/2026-12-30-cloud/sim/local_pre_gate.log) · [DIR-XSIM](../../runs/2026-12-30-directory/sim/xsim.log) · [DIR-RTL](../../runs/2026-12-30-directory/sim/verilator.log) · [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · [DIR-FPGA](../../runs/2026-12-30-directory/fpga/route.rpt) · [DIR-KV260](../../runs/2026-12-30-directory/fpga/board.log) · [DIR-ONEHOT](../../runs/2026-12-30-directory/sim/onehot_gate.log) · [DIR-ECO](../../runs/2026-12-30-directory/sim/eco_gate.log) · [DIR-FOCUS](../../runs/2026-12-30-directory/sim/focus_gate.log) |
| [NAND-ECC-03](IP-NAND-ECC-03.md) | [Checks and limits](V-NAND-ECC-03.md) | [DIR-MOVE](../../runs/2026-12-30-directory/sim/move.log) |

[Experiments and limitations](../retests.md#read-directory-experiments) · [Directory timing](PNR-hbf_rd_dir.md)

## 설계 기록 · HBF용 NAND의 공급량과 수명

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD 초안](../ARD.md)

고성능 NAND가 장시간 가중치를 읽을 때 데이터 무결성, 전력 한도와 복구 가능성을 동시에 유지한다.

## 근거

ARD-01·03·06 및 OCP HBF 0.7.0 표 2~4. 128 플레인과 2 µs는 프로젝트 가정이다.

## 배정된 SoC 요구사항

[SOC-08](SOC-08.md) · SG3 피크 192 GB/s × 16채널에 필요한 병렬성과 읽기 지연을 산정하고 실측한다. ECC, 리프레시, FTL, 온도 제어를 켠 상태의 지속값과 구별한다.

## 검토 조건

모델 상한, 매체 실측, 패키지 전력·열, 제품 신뢰성 한계의 근거를 분리한다. 실측 없는 가정으로 SG3나 수명을 승인하지 않는다.
