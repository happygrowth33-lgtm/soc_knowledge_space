# Keep NAND data intact during recovery

`SOC-03` · [Guide](../guide.md) · [Design status](../../index.html)

Return the correct version of each page across retries, block replacement and restarts. Tell the host when recovery fails.

Architecture goal · [ARD-03](ARD-03.md)

| Subsystem | What it must do |
| --- | --- |
| [NAND scheduling](SS-CMD.md) | Preserve command order and let other planes keep working when one stalls. |
| [Boot and recovery](SS-BOOT.md) | Apply the factory defect map and load the latest complete mapping table after a power loss. |
| [NAND device model](SS-MEDIA.md) | Match the chosen device’s layout, timing, pins and command rules. Record the assumptions behind the model. |
| [Error correction and retry](SS-ECC.md) | Keep the same page version when changing the read voltage. Report warnings and failures accurately. |
| [Block management](SS-FTL.md) | Replace bad blocks, track wear and refresh pages before the data becomes unreliable. |

## How to verify this SoC requirement

[HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85) · [hbf_read.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L38) · [hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151)

Move or rewrite a page between attempts and cut power on both sides of each mapping update. Require one complete mapping after restart. Reads must return the expected committed version or a defined error. No stale success, torn page or false loss is acceptable.

55 requirements across 5 subsystems · 2 blocked · 26 need evidence · 27 passed

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-CMD · NAND scheduling](SS-CMD.md) | [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [hbf_die.md L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L92) | [nand/N05](IP-nand-N05.md) | Only one command owns a busy plane. A different free plane continues to make progress. No command or payload moves to the wrong plane. | [Passed](V-nand-N05.md) | [hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [SS-BOOT · Boot and recovery](SS-BOOT.md) | [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85) · [hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151) | [nand/N12](IP-nand-N12.md) | A clean restart restores all acknowledged pages. After interruption the controller selects a complete valid copy or reports recovery failure. A partial table never becomes active. | [Passed](V-nand-N12.md) | [hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [SS-MEDIA · NAND device model](SS-MEDIA.md) | [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.62](../../raw/hbf.pdf#page=62) · [hbf_read.md L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L19) · [hbf_die.md L43](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L43) | [nand/N19](IP-nand-N19.md) | Every legal address maps to the intended page without aliasing. The next address beyond capacity fails with 0x1. Model assumptions and device parameters remain distinguishable. | [Needs evidence](V-nand-N19.md) | [media](PNR-media.md) · Separate scope |
| [SS-ECC · Error correction and retry](SS-ECC.md) | [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59) · [hbf_read.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L38) · [hbf_read.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L77) | [nand/N30](IP-nand-N30.md) | Return the expected page version or a defined recovery indication. No healthy page may be reported lost. Withhold uncorrectable data and distinguish a corrected warning from a failed read. | [Blocked](V-nand-N30.md) | [hbf_rd_dir](PNR-hbf_rd_dir.md) · Block accepted · review needed<br>[hbf_wr_dir](PNR-hbf_wr_dir.md) · Block accepted · review needed<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [SS-FTL · Block management](SS-FTL.md) | [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118) | [nand/N39](IP-nand-N39.md) | The model reports the exceeded limit within 64 further reads. No spare is allocated twice. The retained map and remaining capacity agree after restart. | [Passed](V-nand-N39.md) | [hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted |

Open question · The earlier host rewrite returned a false 0x4 on one of 64 transfers. The revised read plane passed both rewrite tests across four seeds. Define page-version handling after tag eviction, reset and concurrent writes. The physical KV260 matched 512 simulated results across 32,768 reads using modeled flash. At 900 ps the revised directory misses setup by 618.850 ps at SS and 158.997 ps at FF. Hold, slew, capacitance and detailed routing passed on the selected layout. Close setup and validate host data with real flash.

## 29 December engineering tests

These results cover the stated scenarios. The original review counts remain above.

| Check | Retest | What ran |
| --- | --- | --- |
| [nand/N30](V-nand-N30.md) | Scenario passed | Both host-retry cases failed on the earlier RTL. A later retry now restarts at level 0 when the failed row tag survives invalidation. All 64 replacement beats matched. Both the block loss count and SMART loss count stayed at zero. |
| [need/ecc](V-hbf-ecc.md) | Partial | The channel corrected the retry sequence and passed the read status and lost-page tests. No healthy page was retired in the directed rewrite cases. |

[Open the run report](../../runs/2026-12-29-retry/README.md) · [All follow-ups](../retests.md)

## Read directory evidence

Open a verification record to see what each test covers. Shared tests appear under each related requirement.

| Requirement | Verification | Test logs |
| --- | --- | --- |
| [need/retry](IP-hbf-retry.md) | [Checks and limits](V-hbf-retry.md) | [CLOUD-BOARD](../../runs/2026-12-30-cloud/fpga/board.log) · [CLOUD-BUILD](../../runs/2026-12-30-cloud/fpga/route.rpt) · [CLOUD-XSIM](../../runs/2026-12-30-cloud/sim/xsim.log) · [CLOUD-PREDECODE](../../runs/2026-12-30-cloud/sim/xsim_predecode.log) · [CLOUD-FILL](../../runs/2026-12-30-cloud/sim/xsim_fill.log) · [CLOUD-RTL](../../runs/2026-12-30-cloud/sim/verilator.log) · [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · [CLOUD-LAT](../../runs/2026-12-30-cloud/sim/lat.log) · [CLOUD-GL-PREDECODE](../../runs/2026-12-30-cloud/sim/predecode_gate.log) · [CLOUD-GL-FILL](../../runs/2026-12-30-cloud/sim/fill_gate.log) · [CLOUD-GL-BOTH](../../runs/2026-12-30-cloud/sim/both_gate.log) · [CLOUD-GL-BOTH-TIMING](../../runs/2026-12-30-cloud/sim/both_timing_gate.log) · [CLOUD-GL-BOTH-CLUSTER](../../runs/2026-12-30-cloud/sim/both_cluster_gate.log) · [CLOUD-GL-FILL-TIMING](../../runs/2026-12-30-cloud/sim/fill_timing_gate.log) · [CLOUD-GL-PRE-TIMING](../../runs/2026-12-30-cloud/sim/pre_timing_gate.log) · [CLOUD-GL-ONEHOT-TIMING](../../runs/2026-12-30-cloud/sim/onehot_timing_gate.log) · [CLOUD-GL-LOCAL-CLUSTER](../../runs/2026-12-30-cloud/sim/local_cluster_gate.log) · [CLOUD-GL-LOCAL-FILL](../../runs/2026-12-30-cloud/sim/local_fill_gate.log) · [CLOUD-GL-LOCAL-BOTH](../../runs/2026-12-30-cloud/sim/local_both_gate.log) · [CLOUD-GL-LOCAL-PRE](../../runs/2026-12-30-cloud/sim/local_pre_gate.log) · [DIR-XSIM](../../runs/2026-12-30-directory/sim/xsim.log) · [DIR-RTL](../../runs/2026-12-30-directory/sim/verilator.log) · [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · [DIR-MOVE](../../runs/2026-12-30-directory/sim/move.log) · [DIR-LATENCY](../../runs/2026-12-30-directory/sim/latency.log) · [DIR-FPGA](../../runs/2026-12-30-directory/fpga/route.rpt) · [DIR-KV260](../../runs/2026-12-30-directory/fpga/board.log) · [DIR-ONEHOT](../../runs/2026-12-30-directory/sim/onehot_gate.log) · [DIR-ECO](../../runs/2026-12-30-directory/sim/eco_gate.log) · [DIR-FOCUS](../../runs/2026-12-30-directory/sim/focus_gate.log) |
| [nand/N29](IP-nand-N29.md) | [Checks and limits](V-nand-N29.md) | [CLOUD-BOARD](../../runs/2026-12-30-cloud/fpga/board.log) · [CLOUD-BUILD](../../runs/2026-12-30-cloud/fpga/route.rpt) · [CLOUD-XSIM](../../runs/2026-12-30-cloud/sim/xsim.log) · [CLOUD-PREDECODE](../../runs/2026-12-30-cloud/sim/xsim_predecode.log) · [CLOUD-FILL](../../runs/2026-12-30-cloud/sim/xsim_fill.log) · [CLOUD-RTL](../../runs/2026-12-30-cloud/sim/verilator.log) · [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · [CLOUD-GL-PREDECODE](../../runs/2026-12-30-cloud/sim/predecode_gate.log) · [CLOUD-GL-FILL](../../runs/2026-12-30-cloud/sim/fill_gate.log) · [CLOUD-GL-BOTH](../../runs/2026-12-30-cloud/sim/both_gate.log) · [CLOUD-GL-BOTH-TIMING](../../runs/2026-12-30-cloud/sim/both_timing_gate.log) · [CLOUD-GL-BOTH-CLUSTER](../../runs/2026-12-30-cloud/sim/both_cluster_gate.log) · [CLOUD-GL-FILL-TIMING](../../runs/2026-12-30-cloud/sim/fill_timing_gate.log) · [CLOUD-GL-PRE-TIMING](../../runs/2026-12-30-cloud/sim/pre_timing_gate.log) · [CLOUD-GL-ONEHOT-TIMING](../../runs/2026-12-30-cloud/sim/onehot_timing_gate.log) · [CLOUD-GL-LOCAL-CLUSTER](../../runs/2026-12-30-cloud/sim/local_cluster_gate.log) · [CLOUD-GL-LOCAL-FILL](../../runs/2026-12-30-cloud/sim/local_fill_gate.log) · [CLOUD-GL-LOCAL-BOTH](../../runs/2026-12-30-cloud/sim/local_both_gate.log) · [CLOUD-GL-LOCAL-PRE](../../runs/2026-12-30-cloud/sim/local_pre_gate.log) · [DIR-XSIM](../../runs/2026-12-30-directory/sim/xsim.log) · [DIR-RTL](../../runs/2026-12-30-directory/sim/verilator.log) · [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · [DIR-FPGA](../../runs/2026-12-30-directory/fpga/route.rpt) · [DIR-KV260](../../runs/2026-12-30-directory/fpga/board.log) · [DIR-ONEHOT](../../runs/2026-12-30-directory/sim/onehot_gate.log) · [DIR-ECO](../../runs/2026-12-30-directory/sim/eco_gate.log) · [DIR-FOCUS](../../runs/2026-12-30-directory/sim/focus_gate.log) |
| [need/ecc](IP-hbf-ecc.md) | [Checks and limits](V-hbf-ecc.md) | [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · [DIR-MOVE](../../runs/2026-12-30-directory/sim/move.log) · [DIR-CHANNEL](../../runs/2026-12-30-directory/sim/channel.log) |
| [nand/N30](IP-nand-N30.md) | [Checks and limits](V-nand-N30.md) | [DIR-MOVE](../../runs/2026-12-30-directory/sim/move.log) |

[Experiments and limitations](../retests.md#read-directory-experiments) · [Directory timing](PNR-hbf_rd_dir.md)

## 설계 기록 · NAND 데이터 무결성과 복구

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → SOC-03

코어 명령을 직렬화하고 매핑 세대, 오류 정정, 읽기 재시도, 블록 교체, 부팅 표와 수명 경보를 일관되게 관리한다.

디지털 회귀시험과 공급사별 NAND 분포·보존·수명 증거를 개별 판정한다. ONFI 예제의 수치를 HBF 제품에 대입하지 않는다.

## 하위 검증 기준선

55건 · blocked 2 · gap 26 · pass 27

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [NAND 명령 스케줄러](SS-CMD.md) | 명령의 소유권과 순서를 지키고 정체, 리셋, 무응답에서도 다른 플레인의 진행을 보장한다. | 10 |
| [부팅과 복구](SS-BOOT.md) | 공장 불량 정보를 반영하고 전원 상실 후 완결된 최신 매핑 표를 선택한다. | 11 |
| [NAND 코어 모델과 장치](SS-MEDIA.md) | 기하 구조, 핀, 타이밍과 명령 제약을 구현하고 실제 셀 물성과 모델 가정을 분리한다. | 9 |
| [오류 정정과 읽기 재시도](SS-ECC.md) | 읽기 전압을 바꿔도 같은 페이지 세대를 유지하고 실패와 경고를 정확하게 전달한다. | 8 |
| [블록 관리와 수명](SS-FTL.md) | 불량 블록을 교체하고 마모, 읽기 교란, 데이터 보존과 수명 경보를 관리한다. | 17 |
