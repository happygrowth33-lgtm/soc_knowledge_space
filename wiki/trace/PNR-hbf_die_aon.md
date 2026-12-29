# Always-on logic

**Micro Architecture Planning** · [MA-ADMIN · Management register file](../microarchitecture/MA-ADMIN.md) · [MA-CLK · Reference and identity capture](../microarchitecture/MA-CLK.md) · [MA-LINK-STATE · UCIe link control](../microarchitecture/MA-LINK-STATE.md) · [MA-RAILS · Power sequencing](../microarchitecture/MA-RAILS.md) · [MA-START · Boot and reset sequencing](../microarchitecture/MA-START.md) · [MA-THERM · Thermal rate control](../microarchitecture/MA-THERM.md) · [MA-TRIP · Emergency power shutdown](../microarchitecture/MA-TRIP.md)

`PNR-hbf_die_aon` · [Guide](../guide.md) · [Design status](../../index.html)

Run the reset logic and always-on registers from the reference clock.

Last ASAP7 stage · accepted · [Open block history](../../index.html#pnr/hbf_die_aon)

## 설계 기록 · hbf_die_aon

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[P&R 전체 목록](pnr.md)

all that runs with the reference clock: resets, always-on registers

**기록 단계 · accepted**

| 실행 | 셀 | 매크로 | MHz | 기록된 위반·경고 |
| --- | --- | --- | --- | --- |
| hbf_die_aon_asap7_5000_cg_hard_e1 | 17,244 |  | 1,147 / 773 | 0 routing violations; 1 of 250 output pins too slow with the wire of the neighbour |

주파수는 추출된 TT / SS 값 또는 ≈ 로 표시한 단계 추정값이다.

[원본 표](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/layout_state.md#L67) · [판정 내역](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/flow/plan/judged.md)

## 이 범위를 참조하는 요구사항

| ID | IP·통합 조건 | 구현 | 검증 |
| --- | --- | --- | --- |
| [need/always_on](IP-hbf-always_on.md) | 상시 전원 레지스터 | full | [gap](V-hbf-always_on.md) |
| [need/resets](IP-hbf-resets.md) | 외부 리셋과 데이터 보존 | full | [gap](V-hbf-resets.md) |
| [need/soft_reset](IP-hbf-soft_reset.md) | 레지스터를 통한 리셋 | full | [blocked](V-hbf-soft_reset.md) |
| [need/power_up](IP-hbf-power_up.md) | 전원 인가와 READY 진입 | full | [blocked](V-hbf-power_up.md) |
| [sys/S07](IP-sys-S07.md) | 기동 스트랩과 장치 식별 | partial | [gap](V-sys-S07.md) |
| [need/heat](IP-hbf-heat.md) | 온도 단계별 제어 | full | [gap](V-hbf-heat.md) |
| [need/cattrip](IP-hbf-cattrip.md) | 과열 경보와 상태 유지 | partial | [gap](V-hbf-cattrip.md) |
| [sys/S08](IP-sys-S08.md) | 동작 접합온도와 센서 판독 | partial | [gap](V-sys-S08.md) |
| [sys/S09](IP-sys-S09.md) | 온도 경계의 스로틀 상태 전이 | full | [pass](V-sys-S09.md) |
| [sys/S10](IP-sys-S10.md) | 과열 경보 유지와 해제 | full | [pass](V-sys-S10.md) |
| [sys/S11](IP-sys-S11.md) | 제한 비율 계산과 제어 주기 | full | [pass](V-sys-S11.md) |
| [sys/S12](IP-sys-S12.md) | 채널 리셋 후 제한 비율 재균형 | full | [pass](V-sys-S12.md) |
