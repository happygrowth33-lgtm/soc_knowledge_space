# NAND scheduling

`SS-CMD` · [Guide](../guide.md) · [Design status](../../index.html)

Preserve command order and let other planes keep working when one stalls.

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → SS-CMD · [Open this subsystem](../../index.html#arch/SS-CMD)

## Sources and test procedure

[HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [hbf_die.md L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L92)

**Test setup** · Request a second operation immediately after a command is accepted but before the plane reports busy. Keep other planes active.

**Pass criterion** · Only one command owns a busy plane. A different free plane continues to make progress. No command or payload moves to the wrong plane.

**Save for review** · Cycle-by-cycle command ownership, ready and busy pins, plane IDs and completion order

Example · [nand/N05](IP-nand-N05.md) → [Passed](V-nand-N05.md) → [hbf_cmd](PNR-hbf_cmd.md) · Block accepted / [hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed

## Baseline review · 10 requirements

2 need evidence · 8 passed

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [need/nand_cmd](IP-hbf-nand_cmd.md) | [hbf_requirements.toml L142](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L142) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) · [HBF 0.7.0 p.58](../../raw/hbf.pdf#page=58) · [+1 more](IP-hbf-nand_cmd.md) | Compete reads, programs and erases at the busy boundary. No command may run twice or claim a plane that is already in use. | [Needs evidence](V-hbf-nand_cmd.md) | [hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [nand/N01](IP-nand-N01.md) | [hbf_die.md L82](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L82) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) | Use the low plane bit to select the channel. Preserve the row, read level and command fields. | [Passed](V-nand-N01.md) | [hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [nand/N02](IP-nand-N02.md) | [hbf_die.md L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L92) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) | Keep the command and its payload unchanged until the receiving side accepts it. | [Passed](V-nand-N02.md) | [hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [nand/N03](IP-nand-N03.md) | [hbf_die.md L87](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L87) · [hbf_die.md L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L92) | Measure the gap between accepted commands when the target is ready throughout the run. | [Passed](V-nand-N03.md) | [hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [nand/N04](IP-nand-N04.md) | [hbf_die.md L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L92) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) | A continuous stream of reads must still leave opportunities to program and erase blocks. | [Passed](V-nand-N04.md) | [hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [nand/N05](IP-nand-N05.md) | [hbf_die.md L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L92) | Cover the delay between issuing a command and seeing its busy flag. Only one owner may use the plane. | [Passed](V-nand-N05.md) | [hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [nand/N06](IP-nand-N06.md) | [hbf_die.md L88](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L88) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) | Hold a completed result while the receiver is busy. Deliver it once when the receiver resumes. | [Passed](V-nand-N06.md) | [hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[hbf_dat](PNR-hbf_dat.md) · Clock tree · review needed |
| [nand/N07](IP-nand-N07.md) | [hbf_die.md L86](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L86) | Let the boot engine finish its last command before the normal scheduler takes over. | [Passed](V-nand-N07.md) | [hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[hbf_boot](PNR-hbf_boot.md) · Block accepted |
| [nand/N08](IP-nand-N08.md) | [hbf_die.md L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L76) | Clear stale work, restore ownership and verify the first new command completes correctly. | [Passed](V-nand-N08.md) | [hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[media](PNR-media.md) · Separate scope |
| [nand/N09](IP-nand-N09.md) | [hbf_die.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L77) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19) | Report the timeout, keep healthy planes working and verify recovery before using the plane again. | [Needs evidence](V-nand-N09.md) | [hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[media](PNR-media.md) · Separate scope |

## 설계 기록 · NAND 명령 스케줄러

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → SS-CMD

명령의 소유권과 순서를 지키고 정체, 리셋, 무응답에서도 다른 플레인의 진행을 보장한다.

10건 · gap 2 · pass 8

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/nand_cmd](IP-hbf-nand_cmd.md) | NAND 명령과 스케줄링 | full | [gap](V-hbf-nand_cmd.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N01](IP-nand-N01.md) | 두 코어 채널의 명령 분배 | full | [pass](V-nand-N01.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N02](IP-nand-N02.md) | 명령 정체 중 페이로드 유지 | full | [pass](V-nand-N02.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N03](IP-nand-N03.md) | 무정체 명령 발행 간격 | full | [pass](V-nand-N03.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N04](IP-nand-N04.md) | 쓰기·소거 기아 방지 | full | [pass](V-nand-N04.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N05](IP-nand-N05.md) | 플레인 busy 반영 공백 차단 | full | [pass](V-nand-N05.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N06](IP-nand-N06.md) | 센스 보고 역압과 중복 방지 | full | [pass](V-nand-N06.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) |
| [nand/N07](IP-nand-N07.md) | 부팅 엔진과 일반 경로 소유권 전환 | full | [pass](V-nand-N07.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [hbf_boot · accepted](PNR-hbf_boot.md) |
| [nand/N08](IP-nand-N08.md) | 코어 리셋 후 명령 진행 복구 | full | [pass](V-nand-N08.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [media · 별도 판정](PNR-media.md) |
| [nand/N09](IP-nand-N09.md) | 무응답 플레인 격리와 복귀 | partial | [gap](V-nand-N09.md) | [hbf_cmd · accepted](PNR-hbf_cmd.md) / [media · 별도 판정](PNR-media.md) |
