# Keep NAND fast and reliable over time

`SOC-08` · [Guide](../guide.md) · [Design status](../../index.html)

Measure how much data the flash can supply after retries, maintenance and thermal limits. Check how wear changes the result.

Architecture goal · [ARD-08](ARD-08.md)

| Subsystem | What it must do |
| --- | --- |
| [NAND bandwidth](SS-SUPPLY.md) | Compare the limits of planes, logical units, the scheduler and the bus with measured throughput. |
| [Read recovery](SS-MARGIN.md) | Verify the stored layout, correction limits and the version returned after a retry. |
| [Device lifetime](SS-LIFE.md) | Measure the effects of wear, heat, read disturb and power loss. Check the warnings firmware receives. |

## How to verify this SoC requirement

[HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118) · [npu_hbf_design.md L9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md#L9) · [npu_hbf_design.md L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md#L10)

Measure verified payload across all channels with ECC, correction retries, mapping maintenance and throttling enabled. Record the cold peak, time to first throttle and steady-state throughput separately. Check data integrity, spare capacity and recovery throughout the run.

12 requirements across 3 subsystems · 4 blocked · 1 if selected · 7 planned

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-SUPPLY · NAND bandwidth](SS-SUPPLY.md) | [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [hbf_read.md L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L19) · [npu_hbf_design.md L9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md#L9) | [NAND-BW-01](IP-NAND-BW-01.md) | The ideal calculation yields 94 planes at 2 µs and 141 at 3 µs. Flag the infeasible 128-plane case at 3 µs. Only an actual simultaneous run can close the bandwidth target. | [Test planned](V-NAND-BW-01.md) | [model](PNR-model.md) · Not applicable<br>[hbf_rd_core](PNR-hbf_rd_core.md) · Not run (previously clock tree) · review needed |
| [SS-MARGIN · Read recovery](SS-MARGIN.md) | [HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59) · [hbf_read.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L38) · [hbf_read.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L77) | [NAND-ECC-03](IP-NAND-ECC-03.md) | A 4 KiB page needs 512 ECC bytes under the chosen code, plus metadata. Reject an undersized layout. Never mix page generations or report a false loss after relocation. | [Blocked](V-NAND-ECC-03.md) | [hbf_rd_dir](PNR-hbf_rd_dir.md) · Not run (previously block accepted) · review needed<br>[hbf_wr_dir](PNR-hbf_wr_dir.md) · Not run (previously block accepted) · review needed<br>[hbf_dat](PNR-hbf_dat.md) · Not run (previously clock tree) · review needed |
| [SS-LIFE · Device lifetime](SS-LIFE.md) | [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118) · [npu_hbf_design.md L10](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md#L10) | [NAND-LIFE-03](IP-NAND-LIFE-03.md) | Data and counters remain consistent through refresh and restart. Report steady-state throughput and error distribution. Qualification stays open until the supplier limits and cooling envelope are agreed. | [Blocked](V-NAND-LIFE-03.md) | [hbf_mgt](PNR-hbf_mgt.md) · Not run (previously block accepted)<br>[package](PNR-package.md) · External review |

Open question · At 3 µs the ideal 128-plane ceiling is only 174.76 GB/s per channel. The design’s thermal study also projects about 0.6 TB/s per stack over hours at 8 pJ/bit. Both figures are estimates. Set the product floor only after measuring actual devices and cooling.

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

[ARD-08](ARD-08.md) → SOC-08

SG3 피크 192 GB/s × 16채널에 필요한 병렬성과 읽기 지연을 산정하고 실측한다. ECC, 리프레시, FTL, 온도 제어를 켠 상태의 지속값과 구별한다.

모델 상한, 매체 실측, 패키지 전력·열, 제품 신뢰성 한계의 근거를 분리한다. 실측 없는 가정으로 SG3나 수명을 승인하지 않는다.

## 하위 검증 계획

12건 · 시험 예정 7 · 조건부 1 · 차단 4

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [NAND 병렬성과 유효 공급량](SS-SUPPLY.md) | 스케줄러·플레인·LUN·버스 한계와 실측 대역폭을 분리해 산정하고 채널 동시성을 확인한다. | 4 |
| [저장 형식과 판독 복구](SS-MARGIN.md) | 코드워드 배치부터 재시도·세대 충돌까지 데이터 반환과 오류 보고를 대조한다. | 4 |
| [열·내구성·FTL 운영](SS-LIFE.md) | 마모·교란·전원 장애·열 제한과 FW 경보를 묶어 장시간 운용 조건을 관리한다. | 4 |
