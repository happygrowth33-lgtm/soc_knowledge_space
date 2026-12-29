# Read from all channels at once

`SOC-01` · [Guide](../guide.md) · [Design status](../../index.html)

Measure useful bytes across all 16 independent channels. Verify that the host can read 3.072 TB/s from one stack at speed grade 3.

Architecture goal · [ARD-01](ARD-01.md)

| Subsystem | What it must do |
| --- | --- |
| [Channel bandwidth](SS-IO.md) | Count completed bytes on all active ports during one shared time window. |
| [Host reads](SS-READ.md) | Preserve response order for each ID and return the correct page data and status after writes. |
| [Host writes](SS-WRITE.md) | Assemble 4 KiB pages and wait for a final result before acknowledging each write. |

## How to verify this SoC requirement

[HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.56](../../raw/hbf.pdf#page=56) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [npu_hbf_design.md L9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md#L9)

Run 16 independent channels together. Count each verified payload byte once between common start and stop markers. Every channel must reach 192 GB/s and the sum must reach 3.072 TB/s in that interval. Also check response order, page boundaries and errors.

16 requirements across 3 subsystems · 1 blocked · 1 deferred · 11 need evidence · 3 passed

| Subsystem | Basis | Example IP | Subsystem pass criterion | IP status | Physical targets |
| --- | --- | --- | --- | --- | --- |
| [SS-IO · Channel bandwidth](SS-IO.md) | [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [npu_hbf_design.md L9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md#L9) | [need/rate](IP-hbf-rate.md) | Each channel reaches at least 192 GB/s and the stack reaches 3.072 TB/s. In the isolation run the other 15 channels keep their data and state. | [Needs evidence](V-hbf-rate.md) | [hbf_base_die_ch](PNR-hbf_base_die_ch.md) · Clock tree · review needed<br>[hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Block accepted<br>[system](PNR-system.md) · Separate scope |
| [SS-READ · Host reads](SS-READ.md) | [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.56](../../raw/hbf.pdf#page=56) · [HBF 0.7.0 p.59](../../raw/hbf.pdf#page=59) | [need/read_sizes](IP-hbf-read_sizes.md) | A valid read returns the requested bytes once in ID order. An invalid range returns 0x3 without valid data. Only the last beat asserts RLAST. | [Passed](V-hbf-read_sizes.md) | [hbf_rd_port](PNR-hbf_rd_port.md) · Block accepted |
| [SS-WRITE · Host writes](SS-WRITE.md) | [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60) | [need/write_sizes](IP-hbf-write_sizes.md) | Program a valid page exactly once after the last fragment. Reject malformed writes without committing their data. Report an incomplete page with 0x5 when the configured timer expires. | [Needs evidence](V-hbf-write_sizes.md) | [hbf_wr_dir](PNR-hbf_wr_dir.md) · Block accepted · review needed<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed |

Open question · Agree on the measurement duration and cooling conditions. A one-channel simulation and a short cold run cannot establish the long-run rate. ARD-08 covers media and thermal limits.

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

## 설계 기록 · 스택 대역폭과 호스트 I/O

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → SOC-01

SG3의 16개 채널 각각에서 유효 읽기 192 GB/s를 같은 측정 구간에 확보한다. 스택 합계는 3.072 TB/s 이상이며 처리 중 요청의 주소·순서·상태가 보존되어야 한다.

실제 전체 채널, 온도 조건, 계측 구간을 명시한 결과가 필요하다. 단일 채널 외삽과 냉각 모델을 분리한다.

## 하위 검증 기준선

16건 · blocked 1 · deferred 1 · gap 11 · pass 3

| 서브시스템 | 책임 | 조건 수 |
| --- | --- | --- |
| [채널과 자원](SS-IO.md) | 독립 채널 수와 포트 구성을 식별하고 동시에 전송한 유효 바이트로 등급별 성능을 판정한다. | 5 |
| [호스트 읽기](SS-READ.md) | 페이지 내 읽기 조각과 동일 ID 응답의 순서, 쓰기 뒤 가시성과 상태 코드를 보존한다. | 5 |
| [호스트 쓰기](SS-WRITE.md) | 조각을 4 KiB로 조립하고 완료가 확정된 뒤 응답한다. 실패 범위와 시간 제한을 확인한다. | 6 |
