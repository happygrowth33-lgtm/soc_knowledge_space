# Keep NAND data intact during recovery

`ARD-03` · [Guide](../guide.md) · [Design status](../../index.html)

Return the correct version of each page across retries, block replacement and restarts. Tell the host when recovery fails.

SoC requirement · [SOC-03](SOC-03.md)

## Can the host trust a page after a retry, remap or restart?

A flash page can move while a read is being retried. An older physical address can return plausible bytes from a different version or cause a false data-loss report.

**Source references** · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85) · [hbf_read.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L38) · [hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151)

### Operating conditions

Track the logical address, physical block, mapping generation and retry level independently. The project models 4 KiB pages. Real cell distributions and retention limits depend on the selected die.

### What must pass

Move or rewrite a page between attempts and cut power on both sides of each mapping update. Require one complete mapping after restart. Reads must return the expected committed version or a defined error. No stale success, torn page or false loss is acceptable.

### Firmware responsibilities

Save RDCFG, BLKCFG, COPY, the retry level and the faulting address. Record the original and replacement block before retrying. Preserve the last-spare warning and the retirement map.

### What remains open

The earlier host rewrite returned a false 0x4 on one of 64 transfers. The revised read plane passed both rewrite tests across four seeds. Define page-version handling after tag eviction, reset and concurrent writes. The physical KV260 matched 512 simulated results across 32,768 reads using modeled flash. At 900 ps the revised directory misses setup by 618.850 ps at SS and 158.997 ps at FF. Hold, slew, capacitance and detailed routing passed on the selected layout. Close setup and validate host data with real flash.

## From the SoC to the physical blocks

55 requirements across 5 subsystems · 2 blocked · 26 need evidence · 27 passed

**Blocked reviews** · [need/ecc](V-hbf-ecc.md) · [nand/N30](V-nand-N30.md)

Each subsystem has one example below. Open it for its full IP list, test evidence and layout history.

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-CMD · NAND scheduling](SS-CMD.md) | [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [hbf_die.md L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L92) | [nand/N05](IP-nand-N05.md) | Only one command owns a busy plane. A different free plane continues to make progress. No command or payload moves to the wrong plane. | [Passed](V-nand-N05.md) | [hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [SS-BOOT · Boot and recovery](SS-BOOT.md) | [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [HBF 0.7.0 p.85](../../raw/hbf.pdf#page=85) · [hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151) | [nand/N12](IP-nand-N12.md) | A clean restart restores all acknowledged pages. After interruption the controller selects a complete valid copy or reports recovery failure. A partial table never becomes active. | [Passed](V-nand-N12.md) | [hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [SS-MEDIA · NAND device model](SS-MEDIA.md) | [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.62](../../raw/hbf.pdf#page=62) · [hbf_read.md L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L19) · [hbf_die.md L43](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L43) | [nand/N19](IP-nand-N19.md) | Every legal address maps to the intended page without aliasing. The next address beyond capacity fails with 0x1. Model assumptions and device parameters remain distinguishable. | [Needs evidence](V-nand-N19.md) | [media](PNR-media.md) · Separate scope |
| [SS-ECC · Error correction and retry](SS-ECC.md) | [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59) · [hbf_read.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L38) · [hbf_read.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L77) | [nand/N30](IP-nand-N30.md) | Return the expected page version or a defined recovery indication. No healthy page may be reported lost. Withhold uncorrectable data and distinguish a corrected warning from a failed read. | [Blocked](V-nand-N30.md) | [hbf_rd_dir](PNR-hbf_rd_dir.md) · Block accepted · review needed<br>[hbf_wr_dir](PNR-hbf_wr_dir.md) · Block accepted · review needed<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [SS-FTL · Block management](SS-FTL.md) | [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118) | [nand/N39](IP-nand-N39.md) | The model reports the exceeded limit within 64 further reads. No spare is allocated twice. The retained map and remaining capacity agree after restart. | [Passed](V-nand-N39.md) | [hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted |

### All physical targets

An IP can use several targets. The recorded stage applies to the reviewed block configuration. Open a target for the original report or the scope of its separate review.

| Target | Place and route | Linked IPs | Reason to review again |
| --- | --- | --- | --- |
| [media](PNR-media.md) | Separate scope | 16 | — |
| [system](PNR-system.md) | Separate scope | 1 | — |
| [hbf_blk](PNR-hbf_blk.md) | Block accepted | 12 | — |
| [hbf_boot](PNR-hbf_boot.md) | Block accepted | 12 | — |
| [hbf_cmd](PNR-hbf_cmd.md) | Block accepted | 10 | — |
| [hbf_dat](PNR-hbf_dat.md) | Clock tree | 14 | The write plane now handles ownership and preemption differently. |
| [hbf_ecc_dec](PNR-hbf_ecc_dec.md) | Block accepted | 3 | — |
| [hbf_mgt](PNR-hbf_mgt.md) | Block accepted | 11 | — |
| [hbf_rd_core](PNR-hbf_rd_core.md) | Clock tree | 3 | Check timing again for the read directory. |
| [hbf_rd_dir](PNR-hbf_rd_dir.md) | Block accepted | 3 | The read plane now handles retries and read ownership differently. |
| [hbf_wr_ctl](PNR-hbf_wr_ctl.md) | Block accepted | 1 | Check the write directory connections and timing. |
| [hbf_wr_dir](PNR-hbf_wr_dir.md) | Block accepted | 1 | The signal that confirms a mapping update has changed. |

Related goals · [ARD-01](ARD-01.md) · [ARD-06](ARD-06.md) · [ARD-08](ARD-08.md)

[All architecture goals](../ARD.md) · [Dashboard](../../index.html#arch/ARD-03)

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

[ARD 초안](../ARD.md)

불량 셀, 매핑 변경, 재시작 중에도 같은 논리 페이지의 정상 데이터를 잃거나 잘못 반환하지 않는다.

## 근거

HBF 명령·상태 정의, 저장장치 검토표와 설계의 코어 모델

## 배정된 SoC 요구사항

[SOC-03](SOC-03.md) · 코어 명령을 직렬화하고 매핑 세대, 오류 정정, 읽기 재시도, 블록 교체, 부팅 표와 수명 경보를 일관되게 관리한다.

## 검토 조건

디지털 회귀시험과 공급사별 NAND 분포·보존·수명 증거를 개별 판정한다. ONFI 예제의 수치를 HBF 제품에 대입하지 않는다.
