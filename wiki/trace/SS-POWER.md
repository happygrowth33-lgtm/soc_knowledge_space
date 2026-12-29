# Power and reset

`SS-POWER` · [Guide](../guide.md) · [Design status](../../index.html)

Wait for stable power and clocks before startup. Preserve data across shutdown and reset.

SoC requirement · [SOC-06](SOC-06.md)

| Requirement | Review |
| --- | --- |
| [Keep essential registers available during power changes](IP-hbf-always_on.md) | [Needs evidence](V-hbf-always_on.md) |
| [Protect data across external resets](IP-hbf-resets.md) | [Needs evidence](V-hbf-resets.md) |
| [Restart a channel from firmware](IP-hbf-soft_reset.md) | [Blocked](V-hbf-soft_reset.md) |
| [Bring each channel to Ready](IP-hbf-power_up.md) | [Blocked](V-hbf-power_up.md) |
| [Start each power rail in the right order](IP-sys-S01.md) | [Needs evidence](V-sys-S01.md) |
| [Control how quickly voltage changes](IP-sys-S02.md) | [Needs evidence](V-sys-S02.md) |
| [Keep the rails within their limits during shutdown](IP-sys-S03.md) | [Needs evidence](V-sys-S03.md) |
| [Isolate the high-voltage monitor pins](IP-sys-S04.md) | [Needs evidence](V-sys-S04.md) |
| [Generate stable clocks from the external reference](IP-sys-S05.md) | [Needs evidence](V-sys-S05.md) |
| [Handle a brief drop in supply voltage](IP-sys-S06.md) | [Needs evidence](V-sys-S06.md) |
| [Read the boot settings and device identity](IP-sys-S07.md) | [Needs evidence](V-sys-S07.md) |

## 설계 기록 · 전원·리셋

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → SS-POWER

전원 레일과 기준 클록의 조건을 만족한 뒤 기동하고 리셋 또는 종료 때 데이터를 보존한다.

11건 · blocked 2 · gap 9

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/always_on](IP-hbf-always_on.md) | 상시 전원 레지스터 | full | [gap](V-hbf-always_on.md) | [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [need/resets](IP-hbf-resets.md) | 외부 리셋과 데이터 보존 | full | [gap](V-hbf-resets.md) | [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [need/soft_reset](IP-hbf-soft_reset.md) | 레지스터를 통한 리셋 | full | [blocked](V-hbf-soft_reset.md) | [hbf_die_aon · accepted](PNR-hbf_die_aon.md) |
| [need/power_up](IP-hbf-power_up.md) | 전원 인가와 READY 진입 | full | [blocked](V-hbf-power_up.md) | [hbf_die_aon · accepted](PNR-hbf_die_aon.md) / [hbf_boot · accepted](PNR-hbf_boot.md) |
| [sys/S01](IP-sys-S01.md) | 전원 인가 순서와 램프 시작 | partial | [gap](V-sys-S01.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S02](IP-sys-S02.md) | 전원 상승·하강 기울기 | unknown | [gap](V-sys-S02.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S03](IP-sys-S03.md) | 전원 레일 관계와 종료 순서 | unknown | [gap](V-sys-S03.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S04](IP-sys-S04.md) | 고전압 감시 핀과 절연 | unknown | [gap](V-sys-S04.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S05](IP-sys-S05.md) | 외부 기준 클록과 내부 변환 | partial | [gap](V-sys-S05.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S06](IP-sys-S06.md) | 순간 저전압과 역급전 차단 | partial | [gap](V-sys-S06.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S07](IP-sys-S07.md) | 기동 스트랩과 장치 식별 | partial | [gap](V-sys-S07.md) | [hbf_die_aon · accepted](PNR-hbf_die_aon.md) / [package · 별도 판정](PNR-package.md) |
