# Thermal control

`SS-THERM` · [Guide](../guide.md) · [Design status](../../index.html)

Respond to heat and sensor failures by throttling traffic, raising an alarm or shutting down safely.

SoC requirement · [SOC-06](SOC-06.md)

| Requirement | Review |
| --- | --- |
| [Slow traffic as the stack heats up](IP-hbf-heat.md) | [Needs evidence](V-hbf-heat.md) |
| [Latch a critical temperature alarm](IP-hbf-cattrip.md) | [Needs evidence](V-hbf-cattrip.md) |
| [Measure junction temperature accurately](IP-sys-S08.md) | [Needs evidence](V-sys-S08.md) |
| [Change the traffic rate at the right temperature](IP-sys-S09.md) | [Passed](V-sys-S09.md) |
| [Keep the critical alarm active until it is safe to clear](IP-sys-S10.md) | [Passed](V-sys-S10.md) |
| [Apply the configured thermal limits on time](IP-sys-S11.md) | [Passed](V-sys-S11.md) |
| [Rebalance traffic limits after a channel reset](IP-sys-S12.md) | [Passed](V-sys-S12.md) |
| [Shut down safely if cooling fails](IP-sys-S13.md) | [Needs evidence](V-sys-S13.md) |
| [Handle a missing or stale temperature reading](IP-sys-S14.md) | [Needs evidence](V-sys-S14.md) |

## 설계 기록 · 온도 제어

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → SS-THERM

온도와 센서 오류에 따라 전송량을 제한하고 과열을 알리거나 안전하게 종료한다.

9건 · gap 5 · pass 4

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/heat](IP-hbf-heat.md) | 온도 단계별 제어 | full | [gap](V-hbf-heat.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [need/cattrip](IP-hbf-cattrip.md) | 과열 경보와 상태 유지 | partial | [gap](V-hbf-cattrip.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S08](IP-sys-S08.md) | 동작 접합온도와 센서 판독 | partial | [gap](V-sys-S08.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S09](IP-sys-S09.md) | 온도 경계의 스로틀 상태 전이 | full | [pass](V-sys-S09.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S10](IP-sys-S10.md) | 과열 경보 유지와 해제 | full | [pass](V-sys-S10.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S11](IP-sys-S11.md) | 제한 비율 계산과 제어 주기 | full | [pass](V-sys-S11.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S12](IP-sys-S12.md) | 채널 리셋 후 제한 비율 재균형 | full | [pass](V-sys-S12.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [sys/S13](IP-sys-S13.md) | 냉각 상실 시 패키지 안전 종료 | partial | [gap](V-sys-S13.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [package · 별도 판정](PNR-package.md) |
| [sys/S14](IP-sys-S14.md) | 센서 고장과 갱신 지연 대응 | partial | [gap](V-sys-S14.md) | [hbf_mgt · accepted](PNR-hbf_mgt.md) / [package · 별도 판정](PNR-package.md) |
