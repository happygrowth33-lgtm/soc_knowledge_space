# AXI over UCIe

`SS-AOU` · [Guide](../guide.md) · [Design status](../../index.html)

Check field widths, flow control and HBF messages against an independent implementation.

SoC requirement · [SOC-02](SOC-02.md)

| Requirement | Review |
| --- | --- |
| [Send each command to the right destination](IP-hbf-types.md) | [Needs evidence](V-hbf-types.md) |
| [Return AXI responses to the right requester](IP-ucie-1314.md) | [Passed](V-ucie-1314.md) |
| [Track flow control per channel](IP-ucie-3357.md) | [Passed](V-ucie-3357.md) |
| [Preserve data across host bus widths](IP-ucie-3360.md) | [Needs evidence](V-ucie-3360.md) |
| [Exchange the first HBF Sync message](IP-ucie-3366.1.md) | [Needs evidence](V-ucie-3366.1.md) |
| [Keep all eight SYNC bits intact](IP-ucie-3366.2.md) | [Needs evidence](V-ucie-3366.2.md) |
| [Carry all nine USER bits](IP-ucie-3366.3.md) | [Needs evidence](V-ucie-3366.3.md) |
| [Preserve the full 14-bit transaction ID](IP-ucie-3366.4.md) | [Needs evidence](V-ucie-3366.4.md) |
| [Agree on how to signal a link error](IP-ucie-3366.5.md) | [Needs evidence](V-ucie-3366.5.md) |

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
