# Block management

`SS-FTL` · [Guide](../guide.md) · [Design status](../../index.html)

Replace bad blocks, track wear and refresh pages before the data becomes unreliable.

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → SS-FTL · [Open this subsystem](../../index.html#arch/SS-FTL)

## Sources and test procedure

[HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118)

**Test setup** · Lower the read limit below an active block’s count. Force refresh and a failed replacement while the host reads the block. Restart with the final spare used.

**Pass criterion** · The model reports the exceeded limit within 64 further reads. No spare is allocated twice. The retained map and remaining capacity agree after restart.

**Save for review** · RDLIM, read counters, spare allocation history, retirement bitmap and data comparison

Example · [nand/N39](IP-nand-N39.md) → [Passed](V-nand-N39.md) → [hbf_blk](PNR-hbf_blk.md) · Block accepted / [hbf_mgt](PNR-hbf_mgt.md) · Block accepted

## Baseline review · 17 requirements

10 need evidence · 7 passed

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [need/read_count](IP-hbf-read_count.md) | [hbf_requirements.toml L148](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L148) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [+2 more](IP-hbf-read_count.md) | Count physical reads, check the warning threshold and verify how each counter changes after a refresh. | [Passed](V-hbf-read_count.md) | [hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [need/bad_blocks](IP-hbf-bad_blocks.md) | [hbf_requirements.toml L154](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L154) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.61](../../raw/hbf.pdf#page=61) · [+4 more](IP-hbf-bad_blocks.md) | Handle factory defects and failures during use. Assign each spare once and report retired addresses when spares run out. | [Needs evidence](V-hbf-bad_blocks.md) | [hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [need/reduced](IP-hbf-reduced.md) | [hbf_requirements.toml L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L160) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.50](../../raw/hbf.pdf#page=50) · [+5 more](IP-hbf-reduced.md) | Check the retirement map and usable capacity before and after a restart. Reject every access to a retired address. | [Needs evidence](V-hbf-reduced.md) | [hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [need/wear](IP-hbf-wear.md) | [hbf_requirements.toml L166](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L166) · [HBF 0.7.0 p.72](../../raw/hbf.pdf#page=72) · [HBF 0.7.0 p.76](../../raw/hbf.pdf#page=76) · [+3 more](IP-hbf-wear.md) | Check automatic, host-managed and disabled wear leveling. Every valid address must still return the same data after a move. | [Needs evidence](V-hbf-wear.md) | [hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [need/zones](IP-hbf-zones.md) | [hbf_requirements.toml L172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L172) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.48](../../raw/hbf.pdf#page=48) · [+3 more](IP-hbf-zones.md) | Check addresses, data and erase counts after a swap. Reject an invalid swap without changing either zone. | [Passed](V-hbf-zones.md) | [hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [nand/N35](IP-nand-N35.md) | [hbf_die.md L50](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L50) · [hbf_die.md L51](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L51) | Check each reassignment and verify the capacity report when the device runs out of replacements. | [Passed](V-nand-N35.md) | [hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [nand/N36](IP-nand-N36.md) | [hbf_die.md L50](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L50) | Drive the spare count through the threshold and check the host notification and recovery path. | [Needs evidence](V-nand-N36.md) | [hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [nand/N37](IP-nand-N37.md) | [hbf_die.md L52](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L52) | Switch modes while the device is active. Check that only permitted moves occur and data remains intact. | [Passed](V-nand-N37.md) | [hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [nand/N38](IP-nand-N38.md) | [HBF 0.7.0 p.69](../../raw/hbf.pdf#page=69) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) | Compare the current, average and maximum program/erase counts against the reference counters. | [Passed](V-nand-N38.md) | [hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [nand/N39](IP-nand-N39.md) | [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) | Track reads per physical block and verify that a refresh starts before the safe limit. | [Passed](V-nand-N39.md) | [hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_mgt](PNR-hbf_mgt.md) · Block accepted |
| [need/refresh](IP-hbf-refresh.md) | [hbf_requirements.toml L178](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L178) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [+1 more](IP-hbf-refresh.md) | Trigger a rewrite at the read or retention limit. Verify data, counters and concurrent reads while the mapping changes. | [Needs evidence](V-hbf-refresh.md) | [hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [nand/N34](IP-nand-N34.md) | [hbf_die.md L50](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L50) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) | Identify every page affected by a failed program. Check that unrelated data stays readable. | [Passed](V-nand-N34.md) | [hbf_blk](PNR-hbf_blk.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [nand/N40](IP-nand-N40.md) | [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) | Measure retention on powered devices at the specified temperature and wear level. | [Needs evidence](V-nand-N40.md) | [media](PNR-media.md) · Separate scope |
| [nand/N41](IP-nand-N41.md) | [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) | Document the tested storage time and temperature the device can tolerate without power. | [Needs evidence](V-nand-N41.md) | [media](PNR-media.md) · Separate scope |
| [nand/N43](IP-nand-N43.md) | [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) · [HBF 0.7.0 p.118](../../raw/hbf.pdf#page=118) | Keep a safety margin between the warning threshold and the measured disturbance limit. | [Needs evidence](V-nand-N43.md) | [media](PNR-media.md) · Separate scope |
| [nand/N44](IP-nand-N44.md) | [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) | Check neighboring pages after a write, a failed program and an interrupted program. | [Needs evidence](V-nand-N44.md) | [media](PNR-media.md) · Separate scope |
| [nand/N42](IP-nand-N42.md) | [HBF 0.7.0 p.106](../../raw/hbf.pdf#page=106) | Verify the life estimate and warnings near the endurance limit and document the end-of-life policy. | [Needs evidence](V-nand-N42.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[system](PNR-system.md) · Separate scope |

## 설계 기록 · 블록 관리와 수명

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → SS-FTL

불량 블록을 교체하고 마모, 읽기 교란, 데이터 보존과 수명 경보를 관리한다.

17건 · gap 10 · pass 7

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/read_count](IP-hbf-read_count.md) | 블록별 읽기 횟수와 경고 | full | [pass](V-hbf-read_count.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/bad_blocks](IP-hbf-bad_blocks.md) | 불량 블록 교체와 퇴역 | full | [gap](V-hbf-bad_blocks.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/reduced](IP-hbf-reduced.md) | 퇴역 블록 지도 유지 | full | [gap](V-hbf-reduced.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/wear](IP-hbf-wear.md) | 마모 평준화 | full | [gap](V-hbf-wear.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/zones](IP-hbf-zones.md) | 영역 교환과 소거 횟수 | full | [pass](V-hbf-zones.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [nand/N35](IP-nand-N35.md) | 불량 블록 교체와 예비 소진 | full | [pass](V-nand-N35.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [nand/N36](IP-nand-N36.md) | 마지막 예비 블록 경보 | partial | [gap](V-nand-N36.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [nand/N37](IP-nand-N37.md) | 마모 분산 모드 전환 | full | [pass](V-nand-N37.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [nand/N38](IP-nand-N38.md) | 한계 및 평균 P/E 횟수 조회 | full | [pass](V-nand-N38.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [nand/N39](IP-nand-N39.md) | 리프레시용 물리 블록 읽기 횟수 | full | [pass](V-nand-N39.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_mgt · accepted](PNR-hbf_mgt.md) |
| [need/refresh](IP-hbf-refresh.md) | 보존을 위한 데이터 재기록 | full | [gap](V-hbf-refresh.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N34](IP-nand-N34.md) | 프로그램 실패의 오류 범위 | full | [pass](V-nand-N34.md) | [hbf_blk · accepted](PNR-hbf_blk.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N40](IP-nand-N40.md) | 고온 대기 중 데이터 보존 | unknown | [gap](V-nand-N40.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N41](IP-nand-N41.md) | 전원 차단 후 보존 한계 고지 | partial | [gap](V-nand-N41.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N43](IP-nand-N43.md) | 읽기 교란 한계와 리프레시 여유 | partial | [gap](V-nand-N43.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N44](IP-nand-N44.md) | 인접 셀 프로그램 교란과 부분 손상 | unknown | [gap](V-nand-N44.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N42](IP-nand-N42.md) | 수명 종료와 호스트 경보 정책 | partial | [gap](V-nand-N42.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [system · 별도 판정](PNR-system.md) |
