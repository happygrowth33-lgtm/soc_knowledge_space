# AXI over UCIe

`SS-AOU` · [Guide](../guide.md) · [Design status](../../index.html)

Check field widths, flow control and HBF messages against an independent implementation.

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → SS-AOU · [Open this subsystem](../../index.html#arch/SS-AOU)

## Sources and test procedure

[HBF 0.7.0 p.55](../../raw/hbf.pdf#page=55) · [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) · [AoU 0.8 p.61](https://cdn.sanity.io/files/jpb4ed5r/production/25de1707769f21e4a3916103371d1fb419cadac0.pdf#page=61)

**Test setup** · Run the proposed HBF profile with an independent peer. Vary Sync order and the 14-bit ID and 9-bit USER fields. Try a Basic Profile peer separately.

**Pass criterion** · The expected profile and Sync exchange precede HBF traffic. All fields round-trip unchanged. A Basic Profile session cannot count as an HBF pass.

**Save for review** · Negotiated profile ID, Sync exchange, AXI field comparison and version of each peer

Example · [ucie/3366.1](IP-ucie-3366.1.md) → [Needs evidence](V-ucie-3366.1.md) → [hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted / [npu_link_host](PNR-npu_link_host.md) · Clock tree / [missing](PNR-missing.md) · Separate scope

## Baseline review · 9 requirements

7 need evidence · 2 passed

Each row shows the project’s acceptance condition and the recorded result. A proposed test cannot inherit the result of an older layout.

| IP | Original source | Pass criterion | Verification | Place and route |
| --- | --- | --- | --- | --- |
| [need/types](IP-hbf-types.md) | [hbf_requirements.toml L46](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L46) · [HBF 0.7.0 p.41](../../raw/hbf.pdf#page=41) · [HBF 0.7.0 p.42](../../raw/hbf.pdf#page=42) · [+2 more](IP-hbf-types.md) | Use AxUSER to distinguish flash, scratchpad and management requests. Return the correct type and report unsupported values. | [Needs evidence](V-hbf-types.md) | [hbf_route](PNR-hbf_route.md) · Block accepted<br>[hbf_wr_ctl](PNR-hbf_wr_ctl.md) · Block accepted · review needed |
| [ucie/1314](IP-ucie-1314.md) | [HBF 0.7.0 p.39](../../raw/hbf.pdf#page=39) | Mix ports, IDs and traffic directions while stalling the receiver. Every response must return to the port that issued the request. | [Passed](V-ucie-1314.md) | [hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree |
| [ucie/3357](IP-ucie-3357.md) | [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) | Exhaust credits on one channel and ensure the others continue to make progress without overspending their own credits. | [Passed](V-ucie-3357.md) | [hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree |
| [ucie/3360](IP-ucie-3360.md) | [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) | Convert traffic between supported widths and compare byte positions, masks, ordering and transaction boundaries. | [Needs evidence](V-ucie-3360.md) | [hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree |
| [ucie/3366.1](IP-ucie-3366.1.md) | [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) | After profile negotiation, verify that both ends send and recognize Sync before normal traffic starts. | [Needs evidence](V-ucie-3366.1.md) | [hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree<br>[missing](PNR-missing.md) · Separate scope |
| [ucie/3366.2](IP-ucie-3366.2.md) | [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) | Toggle each bit across message boundaries and compare the reconstructed value at the receiver. | [Needs evidence](V-ucie-3366.2.md) | [hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree<br>[missing](PNR-missing.md) · Separate scope |
| [ucie/3366.3](IP-ucie-3366.3.md) | [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) | Change one USER bit at a time and check it on the receiving side for every applicable message. | [Needs evidence](V-ucie-3366.3.md) | [hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree<br>[missing](PNR-missing.md) · Separate scope |
| [ucie/3366.4](IP-ucie-3366.4.md) | [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) | Exercise all ID bits and reuse the same number on different ports. Each response must match the correct request. | [Needs evidence](V-ucie-3366.4.md) | [hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree<br>[missing](PNR-missing.md) · Separate scope |
| [ucie/3366.5](IP-ucie-3366.5.md) | [HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78) | Confirm the HBF error encoding with an independent partner before assigning any reserved value. | [Needs evidence](V-ucie-3366.5.md) | [hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree<br>[missing](PNR-missing.md) · Separate scope |

## 설계 기록 · AXI over UCIe

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → SS-AOU

채널별 흐름 제어와 필드 폭을 지키고 HBF Profile의 메시지를 독립 상대와 교환한다.

9건 · gap 7 · pass 2

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/types](IP-hbf-types.md) | AxUSER의 명령 종류 구분 | full | [gap](V-hbf-types.md) | [hbf_route · accepted](PNR-hbf_route.md) / [hbf_wr_ctl · accepted · 재검토](PNR-hbf_wr_ctl.md) |
| [ucie/1314](IP-ucie-1314.md) | AXI 응답 귀속 | full | [pass](V-ucie-1314.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) |
| [ucie/3357](IP-ucie-3357.md) | 채널별 흐름 제어 | full | [pass](V-ucie-3357.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) |
| [ucie/3360](IP-ucie-3360.md) | 호스트 데이터 폭 변환 | absent | [gap](V-ucie-3360.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) |
| [ucie/3366.1](IP-ucie-3366.1.md) | Sync 메시지 | absent | [gap](V-ucie-3366.1.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md) |
| [ucie/3366.2](IP-ucie-3366.2.md) | 8비트 SYNC | absent | [gap](V-ucie-3366.2.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md) |
| [ucie/3366.3](IP-ucie-3366.3.md) | 9비트 USER | partial | [gap](V-ucie-3366.3.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md) |
| [ucie/3366.4](IP-ucie-3366.4.md) | 14비트 ID | partial | [gap](V-ucie-3366.4.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md) |
| [ucie/3366.5](IP-ucie-3366.5.md) | Error 메시지 | absent | [gap](V-ucie-3366.5.md) | [hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md) / [missing · 별도 판정](PNR-missing.md) |
