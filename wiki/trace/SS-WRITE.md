# Host writes

`SS-WRITE` · [Guide](../guide.md) · [Design status](../../index.html)

Assemble 4 KiB pages and wait for a final result before acknowledging each write.

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → SS-WRITE · [Open this subsystem](../../index.html#arch/SS-WRITE)

## Sources and test procedure

[HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.60](../../raw/hbf.pdf#page=60)

**Test setup** · Assemble a 4 KiB page across ports from shuffled 64-byte fragments. Omit a fragment, change WLAST and exceed the page boundary in separate runs.

**Pass criterion** · Program a valid page exactly once after the last fragment. Reject malformed writes without committing their data. Report an incomplete page with 0x5 when the configured timer expires.

**Save for review** · Fragment bitmap, AWLEN and WLAST trace, flash program count and write responses

Example · [need/write_sizes](IP-hbf-write_sizes.md) → [Needs evidence](V-hbf-write_sizes.md) → [hbf_wr_dir](PNR-hbf_wr_dir.md) · Block accepted · review needed / [hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed

## Baseline review · 6 requirements

4 need evidence · 2 passed

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [need/write_sizes](IP-hbf-write_sizes.md) | [hbf_requirements.toml L40](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L40) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [+6 more](IP-hbf-write_sizes.md) | Assemble aligned 64-byte to 4 KiB fragments into a single page. Reject bad addresses, lengths and end markers without saving any of the rejected data. | [Needs evidence](V-hbf-write_sizes.md) | [hbf_wr_dir](PNR-hbf_wr_dir.md) · Block accepted · review needed<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed |
| [need/collect](IP-hbf-collect.md) | [hbf_requirements.toml L104](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L104) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61) · [+1 more](IP-hbf-collect.md) | Program a complete page once. If the timer expires before the last fragment arrives, return 0x5 and handle later pages in the right order. | [Passed](V-hbf-collect.md) | [hbf_wr_dir](PNR-hbf_wr_dir.md) · Block accepted · review needed<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed |
| [need/pending](IP-hbf-pending.md) | [hbf_requirements.toml L110](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L110) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61) · [+3 more](IP-hbf-pending.md) | Fill the available slots, reject the next page with 0x4 and check that a completed page releases one slot. | [Needs evidence](V-hbf-pending.md) | [hbf_wr_dir](PNR-hbf_wr_dir.md) · Block accepted · review needed<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed |
| [need/write_order](IP-hbf-write_order.md) | [hbf_requirements.toml L116](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L116) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61) · [+3 more](IP-hbf-write_order.md) | Start at page zero. Report 0x2 for a page already written and 0x6 for a skipped page, with the correct detail code. | [Needs evidence](V-hbf-write_order.md) | [hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed<br>[hbf_blk](PNR-hbf_blk.md) · Block accepted |
| [need/program_fail](IP-hbf-program_fail.md) | [hbf_requirements.toml L122](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L122) · [HBF 0.7.0 p.62](../../raw/hbf.pdf#page=62) · [HBF 0.7.0 p.122](../../raw/hbf.pdf#page=122) | Report the failure, isolate the affected data and verify that unrelated pages remain readable. | [Passed](V-hbf-program_fail.md) | [hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed<br>[hbf_blk](PNR-hbf_blk.md) · Block accepted |
| [need/write_answer](IP-hbf-write_answer.md) | [hbf_requirements.toml L128](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L128) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [+3 more](IP-hbf-write_answer.md) | Send one AXI write response after the data is stored or a final error is known. Check stalls and repeated IDs. | [Needs evidence](V-hbf-write_answer.md) | [hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed |

## 설계 기록 · 호스트 쓰기

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → SS-WRITE

조각을 4 KiB로 조립하고 완료가 확정된 뒤 응답한다. 실패 범위와 시간 제한을 확인한다.

6건 · gap 4 · pass 2

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/write_sizes](IP-hbf-write_sizes.md) | 64 B 조각을 모아 4 KiB 쓰기 | partial | [gap](V-hbf-write_sizes.md) | [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) |
| [need/collect](IP-hbf-collect.md) | 쓰기 조각 수집과 시간 제한 | full | [pass](V-hbf-collect.md) | [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) |
| [need/pending](IP-hbf-pending.md) | 보류할 수 있는 쓰기 수 | full | [gap](V-hbf-pending.md) | [hbf_wr_dir · accepted · 재검토](PNR-hbf_wr_dir.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) |
| [need/write_order](IP-hbf-write_order.md) | 블록 내 페이지 쓰기 순서 | partial | [gap](V-hbf-write_order.md) | [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_blk · accepted](PNR-hbf_blk.md) |
| [need/program_fail](IP-hbf-program_fail.md) | 프로그램 실패 후 복구 | full | [pass](V-hbf-program_fail.md) | [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_blk · accepted](PNR-hbf_blk.md) |
| [need/write_answer](IP-hbf-write_answer.md) | 플래시 저장 후 쓰기 응답 | full | [gap](V-hbf-write_answer.md) | [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) |
