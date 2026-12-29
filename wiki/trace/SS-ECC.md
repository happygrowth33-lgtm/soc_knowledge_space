# Error correction and retry

`SS-ECC` · [Guide](../guide.md) · [Design status](../../index.html)

Keep the same page version when changing the read voltage. Report warnings and failures accurately.

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → SS-ECC · [Open this subsystem](../../index.html#arch/SS-ECC)

## Sources and test procedure

[HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59) · [hbf_read.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L38) · [hbf_read.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L77)

**Test setup** · Inject recoverable and uncorrectable errors. Move a page between retry levels, then repeat with a host rewrite between separate retry commands.

**Pass criterion** · Return the expected page version or a defined recovery indication. No healthy page may be reported lost. Withhold uncorrectable data and distinguish a corrected warning from a failed read.

**Save for review** · Generation numbers, physical addresses, retry voltages, expected bytes, correction count and response per beat

Example · [nand/N30](IP-nand-N30.md) → [Blocked](V-nand-N30.md) → [hbf_rd_dir](PNR-hbf_rd_dir.md) · Block accepted · review needed / [hbf_wr_dir](PNR-hbf_wr_dir.md) · Block accepted · review needed / [hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed / [hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed

## Baseline review · 8 requirements

2 blocked · 3 need evidence · 3 passed

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [need/ecc](IP-hbf-ecc.md) | [hbf_requirements.toml L136](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L136) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.57](../../raw/hbf.pdf#page=57) · [+3 more](IP-hbf-ecc.md) | Return the original data within the correction limit. Report an uncorrectable read reliably and back the residual error target with measurements. | [Blocked](V-hbf-ecc.md) | [hbf_ecc_dec](PNR-hbf_ecc_dec.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [nand/N28](IP-nand-N28.md) | [hbf_read.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L77) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) | Inject faults below, at and above the correction limit and check both the data and the reported result. | [Passed](V-nand-N28.md) | [hbf_ecc_dec](PNR-hbf_ecc_dec.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [nand/N31](IP-nand-N31.md) | [hbf_read.md L36](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L36) | Return valid corrected data and raise the configured warning when the correction threshold is reached. | [Passed](V-nand-N31.md) | [hbf_ecc_dec](PNR-hbf_ecc_dec.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [need/retry](IP-hbf-retry.md) | [hbf_requirements.toml L90](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L90) · [HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.57](../../raw/hbf.pdf#page=57) · [+3 more](IP-hbf-retry.md) | Check both host and device retries. At every step, verify the requested level, retry limit, final status and returned data. | [Needs evidence](V-hbf-retry.md) | [hbf_rd_dir](PNR-hbf_rd_dir.md) · Block accepted · review needed<br>[hbf_rd_core](PNR-hbf_rd_core.md) · Clock tree · review needed |
| [nand/N29](IP-nand-N29.md) | [hbf_read.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L38) | Check the read level and stopping rule for both retry modes. Report the final outcome to the right requester. | [Passed](V-nand-N29.md) | [hbf_rd_dir](PNR-hbf_rd_dir.md) · Block accepted · review needed<br>[hbf_rd_core](PNR-hbf_rd_core.md) · Clock tree · review needed |
| [nand/N30](IP-nand-N30.md) | [hbf_read.md L38](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L38) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) | If a page moves during a retry, keep reading the same version or restart safely. Never report a healthy page as lost or return data from another version. | [Blocked](V-nand-N30.md) | [hbf_rd_dir](PNR-hbf_rd_dir.md) · Block accepted · review needed<br>[hbf_wr_dir](PNR-hbf_wr_dir.md) · Block accepted · review needed<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [nand/N32](IP-nand-N32.md) | [hbf_read.md L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_read.md#L66) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) | Collect raw error distributions across temperature, retention time and erase cycles using real media. | [Needs evidence](V-nand-N32.md) | [media](PNR-media.md) · Separate scope |
| [nand/N33](IP-nand-N33.md) | [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) | Report the observed error rate, sample size and confidence bound for the target workload. | [Needs evidence](V-nand-N33.md) | [media](PNR-media.md) · Separate scope |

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

## 설계 기록 · 오류 정정과 읽기 재시도

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → SS-ECC

읽기 전압을 바꿔도 같은 페이지 세대를 유지하고 실패와 경고를 정확하게 전달한다.

8건 · blocked 2 · gap 3 · pass 3

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/ecc](IP-hbf-ecc.md) | 오류 정정과 비트 손실률 | full | [blocked](V-hbf-ecc.md) | [hbf_ecc_dec · accepted](PNR-hbf_ecc_dec.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N28](IP-nand-N28.md) | 코드워드의 오류 정정 경계 | full | [pass](V-nand-N28.md) | [hbf_ecc_dec · accepted](PNR-hbf_ecc_dec.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N31](IP-nand-N31.md) | 고정정 워드 경고와 데이터 유효성 | full | [pass](V-nand-N31.md) | [hbf_ecc_dec · accepted](PNR-hbf_ecc_dec.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [need/retry](IP-hbf-retry.md) | 읽기 전압을 바꿔 재시도 | partial | [gap](V-hbf-retry.md) | [hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md) |
| [nand/N29](IP-nand-N29.md) | 호스트·자동 판독 재시도 | full | [pass](V-nand-N29.md) | [hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md) |
| [nand/N30](IP-nand-N30.md) | 매핑 변경 중 재시도 데이터 일관성 | partial | [blocked · 관찰](V-nand-N30.md) | [hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N32](IP-nand-N32.md) | 수명·온도별 원시 셀 오류 분포 | unknown | [gap](V-nand-N32.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N33](IP-nand-N33.md) | 정정 후 비트 오류율 한계 | unknown | [gap](V-nand-N33.md) | [media · 별도 판정](PNR-media.md) |
