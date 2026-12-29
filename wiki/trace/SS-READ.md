# Host reads

`SS-READ` · [Guide](../guide.md) · [Design status](../../index.html)

Preserve response order for each ID and return the correct page data and status after writes.

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → SS-READ · [Open this subsystem](../../index.html#arch/SS-READ)

## Sources and test procedure

[HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.56](../../raw/hbf.pdf#page=56) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59)

**Test setup** · Sweep all 64 legal read lengths, the final 64-byte position in a page, unaligned starts and bursts crossing the 4 KiB boundary. Mix repeated and distinct IDs.

**Pass criterion** · A valid read returns the requested bytes once in ID order. An invalid range returns 0x3 without valid data. Only the last beat asserts RLAST.

**Save for review** · AXI request and response log, expected page bytes and a list of mismatched beats

Example · [need/read_sizes](IP-hbf-read_sizes.md) → [Passed](V-hbf-read_sizes.md) → [hbf_rd_port](PNR-hbf_rd_port.md) · Block accepted

## Baseline review · 5 requirements

1 blocked · 3 need evidence · 1 passed

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [need/read_sizes](IP-hbf-read_sizes.md) | [hbf_requirements.toml L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L34) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [+2 more](IP-hbf-read_sizes.md) | Accept aligned reads from 64 bytes to 4 KiB in 64-byte steps. Reject a burst that crosses a 4 KiB page boundary. | [Passed](V-hbf-read_sizes.md) | [hbf_rd_port](PNR-hbf_rd_port.md) · Block accepted |
| [need/read_order](IP-hbf-read_order.md) | [hbf_requirements.toml L78](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L78) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [+2 more](IP-hbf-read_order.md) | Keep the original order for requests that share an ID. Independent IDs may finish in a different order. | [Needs evidence](V-hbf-read_order.md) | [hbf_rd_port](PNR-hbf_rd_port.md) · Block accepted |
| [need/batch](IP-hbf-batch.md) | [hbf_requirements.toml L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L72) · [HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.56](../../raw/hbf.pdf#page=56) · [+1 more](IP-hbf-batch.md) | A batch hint should release pending reads across ports and planes without waiting for the timer. Without a hint, honor the configured delay. | [Needs evidence](V-hbf-batch.md) | [hbf_rd_core](PNR-hbf_rd_core.md) · Clock tree · review needed |
| [need/read_status](IP-hbf-read_status.md) | [hbf_requirements.toml L84](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L84) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [+7 more](IP-hbf-read_status.md) | Distinguish a corrected read from lost data, a blocked request or an invalid address. Moving a page during a retry must never turn a good read into a loss report. | [Blocked](V-hbf-read_status.md) | [hbf_rd_port](PNR-hbf_rd_port.md) · Block accepted<br>[hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [need/raw](IP-hbf-raw.md) | [hbf_requirements.toml L96](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L96) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59) | Return the new data or report a pending write with 0xA. Never return an older copy as a successful read. | [Needs evidence](V-hbf-raw.md) | [hbf_rd_dir](PNR-hbf_rd_dir.md) · Block accepted · review needed<br>[hbf_route](PNR-hbf_route.md) · Block accepted<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |

## 29 December engineering tests

These results cover the stated scenarios. The original review counts remain above.

| Check | Retest | What ran |
| --- | --- | --- |
| [need/read_status](V-hbf-read_status.md) | Scenario passed | The old directed test ended with a spurious 0x4. The repaired case returned 64 OK beats with the replacement bytes. The read_codes and lost_pages regressions passed. |

[Open the run report](../../runs/2026-12-29-retry/README.md) · [All follow-ups](../retests.md)

## Read directory evidence

Open a verification record to see what each test covers. Shared tests appear under each related requirement.

| Requirement | Verification | Test logs |
| --- | --- | --- |
| [need/read_status](IP-hbf-read_status.md) | [Checks and limits](V-hbf-read_status.md) | [CLOUD-BOARD](../../runs/2026-12-30-cloud/fpga/board.log) · [CLOUD-BUILD](../../runs/2026-12-30-cloud/fpga/route.rpt) · [CLOUD-XSIM](../../runs/2026-12-30-cloud/sim/xsim.log) · [CLOUD-PREDECODE](../../runs/2026-12-30-cloud/sim/xsim_predecode.log) · [CLOUD-FILL](../../runs/2026-12-30-cloud/sim/xsim_fill.log) · [CLOUD-RTL](../../runs/2026-12-30-cloud/sim/verilator.log) · [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · [CLOUD-GL-PREDECODE](../../runs/2026-12-30-cloud/sim/predecode_gate.log) · [CLOUD-GL-FILL](../../runs/2026-12-30-cloud/sim/fill_gate.log) · [CLOUD-GL-BOTH](../../runs/2026-12-30-cloud/sim/both_gate.log) · [CLOUD-GL-BOTH-TIMING](../../runs/2026-12-30-cloud/sim/both_timing_gate.log) · [CLOUD-GL-BOTH-CLUSTER](../../runs/2026-12-30-cloud/sim/both_cluster_gate.log) · [CLOUD-GL-FILL-TIMING](../../runs/2026-12-30-cloud/sim/fill_timing_gate.log) · [CLOUD-GL-PRE-TIMING](../../runs/2026-12-30-cloud/sim/pre_timing_gate.log) · [CLOUD-GL-ONEHOT-TIMING](../../runs/2026-12-30-cloud/sim/onehot_timing_gate.log) · [CLOUD-GL-LOCAL-CLUSTER](../../runs/2026-12-30-cloud/sim/local_cluster_gate.log) · [CLOUD-GL-LOCAL-FILL](../../runs/2026-12-30-cloud/sim/local_fill_gate.log) · [CLOUD-GL-LOCAL-BOTH](../../runs/2026-12-30-cloud/sim/local_both_gate.log) · [CLOUD-GL-LOCAL-PRE](../../runs/2026-12-30-cloud/sim/local_pre_gate.log) · [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · [DIR-MOVE](../../runs/2026-12-30-directory/sim/move.log) · [DIR-CHANNEL](../../runs/2026-12-30-directory/sim/channel.log) |
| [need/read_sizes](IP-hbf-read_sizes.md) | [Checks and limits](V-hbf-read_sizes.md) | [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · [CLOUD-LAT](../../runs/2026-12-30-cloud/sim/lat.log) · [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · [DIR-LATENCY](../../runs/2026-12-30-directory/sim/latency.log) |
| [need/read_order](IP-hbf-read_order.md) | [Checks and limits](V-hbf-read_order.md) | [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) |
| [need/raw](IP-hbf-raw.md) | [Checks and limits](V-hbf-raw.md) | [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) · [DIR-CHANNEL](../../runs/2026-12-30-directory/sim/channel.log) |
| [need/batch](IP-hbf-batch.md) | [Checks and limits](V-hbf-batch.md) | [CLOUD-READ](../../runs/2026-12-30-cloud/sim/read.log) · [DIR-READ](../../runs/2026-12-30-directory/sim/read.log) |

[Experiments and limitations](../retests.md#read-directory-experiments) · [Directory timing](PNR-hbf_rd_dir.md)

## 설계 기록 · 호스트 읽기

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → SS-READ

페이지 내 읽기 조각과 동일 ID 응답의 순서, 쓰기 뒤 가시성과 상태 코드를 보존한다.

5건 · blocked 1 · gap 3 · pass 1

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/read_sizes](IP-hbf-read_sizes.md) | 64 B 단위의 페이지 내 읽기 | full | [pass](V-hbf-read_sizes.md) | [hbf_rd_port · accepted](PNR-hbf_rd_port.md) |
| [need/read_order](IP-hbf-read_order.md) | 동일 ID의 읽기 응답 순서 | partial | [gap](V-hbf-read_order.md) | [hbf_rd_port · accepted](PNR-hbf_rd_port.md) |
| [need/batch](IP-hbf-batch.md) | 같은 페이지의 읽기 묶음 | partial | [gap](V-hbf-batch.md) | [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md) |
| [need/read_status](IP-hbf-read_status.md) | 읽기 상태 코드와 오류 보고 | full | [blocked](V-hbf-read_status.md) | [hbf_rd_port · accepted](PNR-hbf_rd_port.md) / [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/raw](IP-hbf-raw.md) | 쓰기 후 읽기의 일관성 | partial | [gap](V-hbf-raw.md) | [hbf_rd_dir · accepted · 재검토](PNR-hbf_rd_dir.md) / [hbf_route · accepted](PNR-hbf_route.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
