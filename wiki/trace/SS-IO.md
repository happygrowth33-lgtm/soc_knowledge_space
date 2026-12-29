# Channel bandwidth

`SS-IO` · [Guide](../guide.md) · [Design status](../../index.html)

Count completed bytes on all active ports during one shared time window.

SoC requirement · [SOC-01](SOC-01.md)

| Requirement | Review |
| --- | --- |
| [Keep all 16 channels independent](IP-hbf-channels.md) | [Needs evidence](V-hbf-channels.md) |
| [Sustain 3.072 TB/s from one HBF stack](IP-hbf-rate.md) | [Needs evidence](V-hbf-rate.md) |
| [Select a supported link speed](IP-hbf-grades.md) | [Needs evidence](V-hbf-grades.md) |
| [Report the actual flash layout](IP-hbf-geometry.md) | [Needs evidence](V-hbf-geometry.md) |
| [Expose only the scratchpad capacity that exists](IP-hbf-scratchpad.md) | [Deferred](V-hbf-scratchpad.md) |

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
