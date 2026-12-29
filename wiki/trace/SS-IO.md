# Channel bandwidth

`SS-IO` · [Guide](../guide.md) · [Design status](../../index.html)

Count completed bytes on all active ports during one shared time window.

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → SS-IO · [Open this subsystem](../../index.html#arch/SS-IO)

## Sources and test procedure

[HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [npu_hbf_design.md L9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md#L9)

**Test setup** · Use SG3, run all 16 channels together and count unique completed payload bytes over the same interval. Reset one channel in a separate isolation run.

**Pass criterion** · Each channel reaches at least 192 GB/s and the stack reaches 3.072 TB/s. In the isolation run the other 15 channels keep their data and state.

**Save for review** · Per-channel byte counters, start and end timestamps, retry counts and temperature trace

Example · [need/rate](IP-hbf-rate.md) → [Needs evidence](V-hbf-rate.md) → [hbf_base_die_ch](PNR-hbf_base_die_ch.md) · Clock tree · review needed / [hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Block accepted / [system](PNR-system.md) · Separate scope

## Baseline review · 5 requirements

1 deferred · 4 need evidence

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [need/channels](IP-hbf-channels.md) | [hbf_requirements.toml L16](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L16) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [+7 more](IP-hbf-channels.md) | Run all 16 channels together. Changing one clock or resetting one channel must leave the other channels’ data and state intact. | [Needs evidence](V-hbf-channels.md) | [hbf_base_die_ch](PNR-hbf_base_die_ch.md) · Clock tree · review needed<br>[hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Block accepted<br>[system](PNR-system.md) · Separate scope |
| [need/rate](IP-hbf-rate.md) | [hbf_requirements.toml L22](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L22) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) | At speed grade 3, all 16 channels must deliver at least 192 GB/s each. Measure them over the same interval and count each completed byte once. | [Needs evidence](V-hbf-rate.md) | [hbf_base_die_ch](PNR-hbf_base_die_ch.md) · Clock tree · review needed<br>[hbf_base_die_fdi](PNR-hbf_base_die_fdi.md) · Block accepted<br>[system](PNR-system.md) · Separate scope |
| [need/grades](IP-hbf-grades.md) | [hbf_requirements.toml L28](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L28) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.29](../../raw/hbf.pdf#page=29) · [+8 more](IP-hbf-grades.md) | Check 8, 16 and 32 GT/s and the supported combinations of one, two or four AXI ports per channel. Reject configurations the device does not advertise. | [Needs evidence](V-hbf-grades.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted |
| [need/geometry](IP-hbf-geometry.md) | [hbf_requirements.toml L235](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L235) · [HBF 0.7.0 p.15](../../raw/hbf.pdf#page=15) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [+7 more](IP-hbf-geometry.md) | Compare the reported die, plane, block and page counts with the address decoder. Probe the first and last addresses of each region. | [Needs evidence](V-hbf-geometry.md) | [hbf_mgt](PNR-hbf_mgt.md) · Block accepted<br>[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted |
| [need/scratchpad](IP-hbf-scratchpad.md) | [hbf_requirements.toml L64](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L64) · [HBF 0.7.0 p.16](../../raw/hbf.pdf#page=16) · [HBF 0.7.0 p.57](../../raw/hbf.pdf#page=57) · [+2 more](IP-hbf-scratchpad.md) | If enabled, check capacity, priority and reset behavior. If omitted, report zero capacity and reject access as specified. | [Deferred](V-hbf-scratchpad.md) | [optional](PNR-optional.md) · Separate scope |

## 설계 기록 · 채널과 자원

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-01](ARD-01.md) → [SOC-01](SOC-01.md) → SS-IO

독립 채널 수와 포트 구성을 식별하고 동시에 전송한 유효 바이트로 등급별 성능을 판정한다.

5건 · deferred 1 · gap 4

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/channels](IP-hbf-channels.md) | 독립 클록으로 동작하는 16개 채널 | full | [gap](V-hbf-channels.md) | [hbf_base_die_ch · clock tree · 재검토](PNR-hbf_base_die_ch.md) / [hbf_base_die_fdi · accepted](PNR-hbf_base_die_fdi.md) / [system · 별도 판정](PNR-system.md) |
| [need/rate](IP-hbf-rate.md) | 스택당 3.072 TB/s 읽기 대역폭 | full | [gap](V-hbf-rate.md) | [hbf_base_die_ch · clock tree · 재검토](PNR-hbf_base_die_ch.md) / [hbf_base_die_fdi · accepted](PNR-hbf_base_die_fdi.md) / [system · 별도 판정](PNR-system.md) |
| [need/grades](IP-hbf-grades.md) | 속도 등급과 채널별 AXI 포트 | partial | [gap](V-hbf-grades.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md) |
| [need/geometry](IP-hbf-geometry.md) | 다이·플레인·페이지 구성 정보 | full | [gap](V-hbf-geometry.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_link_dev · accepted](PNR-hbf_link_dev.md) |
| [need/scratchpad](IP-hbf-scratchpad.md) | 베이스 다이의 스크래치패드 | deferred | [deferred](V-hbf-scratchpad.md) | [optional · 별도 판정](PNR-optional.md) |
