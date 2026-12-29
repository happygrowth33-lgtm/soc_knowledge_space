# SYS · SDD

[All domains](../SDD.md) · [판정 기준](../SDD-workflow.md)

The first path belongs to Knowledge Space. Concept to GDS allocations follow when linked. Linked files and historical runs are evidence for review. Approval is recorded separately.

## IP-sys-S01

**[sys/S01](../../index.html#sdd/sys/S01) · Start each power rail in the right order**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-sys-S01](../trace/IP-sys-S01.md) → [V-sys-S01](../trace/V-sys-S01.md)

**Micro Architecture Planning** · [MA-RAILS](../microarchitecture/MA-RAILS.md#ip-sys-s01) (primary)

**요구사항** VCCE 안정화와 VCCT 최소 DC 도달 후 100 µs 조건을 충족한 뒤 VPPH·VPPL을 올리고 전원 준비 전 리셋을 해제하지 않는다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-POWER` 전원과 클록 → `SS-RAILS` 전원 시퀀스 → `sys/S01`

공급 레일·기준 클록·기동 핀 조건을 지키고 전원 이상 때 경계를 격리한다. 레일 순서와 기울기·감시·절연 조건을 지키고 저전압을 안전하게 처리한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_aon.sv L193](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L193)
- implementation · [rtl/hbf/hbf_base_die.sv L116](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L116)

- `AON_FIRST` · +0x204 · RO · 첫 전압 항목의 오프셋이다.
- `AON_LAST` · +0x208 · RO · 마지막 전압 항목의 오프셋이다.
- `AON_VPR` · +0x200 · RO · 전압 목록 참조다.
- `VCCE` · +0x210 · RO · VCCE 전원 정보다.
- `VCCQ` · +0x214 · RO · VCCQ 전원 정보다.
- `VCCT` · +0x218 · RO · VCCT 전원 정보다.
- `VPPH` · +0x21C · RO · VPPH 전원 정보다.
- `VPPL` · +0x220 · RO · VPPL 전원 정보다.

**세부 수용 조건** 0/1 통과

- `sys/S01/required` · **gap** · 각 레일의 램프 시작·완료, vdd_ok, reset, READY를 같은 오실로스코프 시간축에 기록한다.

**다음 조치 · 담당 제안 보드·PMIC·전원 검증** 논리 준비 신호는 있다. 실제 PMIC 시퀀스가 필요하다. 보완 후 지정 조건을 재검증한다.

## IP-sys-S02

**[sys/S02](../../index.html#sdd/sys/S02) · Control how quickly voltage changes**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-sys-S02](../trace/IP-sys-S02.md) → [V-sys-S02](../trace/V-sys-S02.md)

**Micro Architecture Planning** · [MA-RAILS](../microarchitecture/MA-RAILS.md#ip-sys-s02) (primary)

**요구사항** 모든 전원 레일의 상승과 하강이 20 µs/V~20 ms/V 범위이고 램프 시간은 200 ms 미만이다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-POWER` 전원과 클록 → `SS-RAILS` 전원 시퀀스 → `sys/S02`

공급 레일·기준 클록·기동 핀 조건을 지키고 전원 이상 때 경계를 격리한다. 레일 순서와 기울기·감시·절연 조건을 지키고 저전압을 안전하게 처리한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S02/required` · **gap** · 최소·최대 부하와 냉간·고온 조건에서 레일별 양방향 경계값을 추출한다.

**다음 조치 · 담당 제안 보드·PMIC·전원 검증** 최소·최대 부하와 냉간·고온 조건에서 레일별 양방향 경계값을 추출한다.

## IP-sys-S03

**[sys/S03](../../index.html#sdd/sys/S03) · Keep the rails within their limits during shutdown**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-sys-S03](../trace/IP-sys-S03.md) → [V-sys-S03](../trace/V-sys-S03.md)

**Micro Architecture Planning** · [MA-RAILS](../microarchitecture/MA-RAILS.md#ip-sys-s03) (primary)

**요구사항** 구간별 전압 관계를 승인된 시퀀스와 대조한다. VCCE 하강 시 VPPH·VPPL은 완전 방전까지 VCCE보다 낮아야 한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-POWER` 전원과 클록 → `SS-RAILS` 전원 시퀀스 → `sys/S03`

공급 레일·기준 클록·기동 핀 조건을 지키고 전원 이상 때 경계를 격리한다. 레일 순서와 기울기·감시·절연 조건을 지키고 저전압을 안전하게 처리한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S03/required` · **gap** · 정상 동작과 과도 구간의 적용 범위를 명확히 정한 뒤 전원 파형의 모든 위반을 검사한다.

**다음 조치 · 담당 제안 보드·PMIC·전원 검증** 정상 동작과 과도 구간의 적용 범위를 명확히 정한 뒤 전원 파형의 모든 위반을 검사한다.

## IP-sys-S04

**[sys/S04](../../index.html#sdd/sys/S04) · Isolate the high-voltage monitor pins**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-sys-S04](../trace/IP-sys-S04.md) → [V-sys-S04](../trace/V-sys-S04.md)

**Micro Architecture Planning** · [MA-RAILS](../microarchitecture/MA-RAILS.md#ip-sys-s04) (primary)

**요구사항** Vmon 경로는 12 V 한계를 지키고 베이스 다이는 통과 경로를, 코어 다이는 요구된 ESD 보호를 제공한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-POWER` 전원과 클록 → `SS-RAILS` 전원 시퀀스 → `sys/S04`

공급 레일·기준 클록·기동 핀 조건을 지키고 전원 이상 때 경계를 격리한다. 레일 순서와 기울기·감시·절연 조건을 지키고 저전압을 안전하게 처리한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S04/required` · **gap** · VPGM·VERA 최대 파형과 비인가 상태 역급전, 절연 및 클램프 정격을 소자 모델과 실측으로 대조한다.

**다음 조치 · 담당 제안 보드·PMIC·전원 검증** VPGM·VERA 최대 파형과 비인가 상태 역급전, 절연 및 클램프 정격을 소자 모델과 실측으로 대조한다.

## IP-sys-S05

**[sys/S05](../../index.html#sdd/sys/S05) · Generate stable clocks from the external reference**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-sys-S05](../trace/IP-sys-S05.md) → [V-sys-S05](../trace/V-sys-S05.md)

**Micro Architecture Planning** · [MA-CLK](../microarchitecture/MA-CLK.md#ip-sys-s05) (primary) · [MA-STA](../microarchitecture/MA-STA.md#ip-sys-s05) (shared)

**요구사항** 100 MHz 외부 기준에서 필요한 내부 기준 및 800 MHz UCIe 사이드밴드 클록을 만들고 lock 이전에 사용하지 않는다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-POWER` 전원과 클록 → `SS-CLK` 클록·식별 → `sys/S05`

공급 레일·기준 클록·기동 핀 조건을 지키고 전원 이상 때 경계를 격리한다. 기준 클록을 변환하고 리셋 후 스트랩과 장치 식별 정보를 고정한다.

**Concept to GDS · shared** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PHYSICAL` 다이 구현과 타이밍 → `SS-STA` 클록·리셋 검증 → `sys/S05`

설계별 클록·면적·배선 한계를 만족하고 타일 간 클록과 리셋 도메인 경계를 검증한다. 위상 편차와 도메인 교차 및 합성 타이밍을 각각 점검한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_base_die.sv L116](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L116)

**세부 수용 조건** 0/1 통과

- `sys/S05/required` · **gap** · 클록 주파수·지터·정지 및 재획득 조건을 적용해 PLL lock과 리셋 순서를 대조한다.

**다음 조치 · 담당 제안 보드·PMIC·전원 검증** 내부 refclk 포트만으로 외부 PLL과 지터 허용치를 입증할 수 없다. 보완 후 지정 조건을 재검증한다.

## IP-sys-S06

**[sys/S06](../../index.html#sdd/sys/S06) · Handle a brief drop in supply voltage**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-sys-S06](../trace/IP-sys-S06.md) → [V-sys-S06](../trace/V-sys-S06.md)

**Micro Architecture Planning** · [MA-RAILS](../microarchitecture/MA-RAILS.md#ip-sys-s06) (primary)

**요구사항** 일부 전원만 떨어져도 비인가 도메인에서 유효 명령이나 쓰기 응답이 생성되지 않고 복귀 후 오래된 거래가 남지 않는다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-POWER` 전원과 클록 → `SS-RAILS` 전원 시퀀스 → `sys/S06`

공급 레일·기준 클록·기동 핀 조건을 지키고 전원 이상 때 경계를 격리한다. 레일 순서와 기울기·감시·절연 조건을 지키고 저전압을 안전하게 처리한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_rst.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L139)
- implementation · [rtl/hbf/hbf_sync_iso.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_sync_iso.sv#L1)

**세부 수용 조건** 0/1 통과

- `sys/S06/required` · **gap** · 전원 도메인별 전압 강하와 리셋 순서를 교차한 전원 인지 시뮬레이션 및 보드 시험을 수행한다.

**다음 조치 · 담당 제안 보드·PMIC·전원 검증** 동기화·격리 구조는 있다. 전원 의도 파일과 실물 강하 파형 검증이 필요하다. 보완 후 지정 조건을 재검증한다.

## IP-sys-S07

**[sys/S07](../../index.html#sdd/sys/S07) · Read the boot settings and device identity**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-sys-S07](../trace/IP-sys-S07.md) → [V-sys-S07](../trace/V-sys-S07.md)

**Micro Architecture Planning** · [MA-CLK](../microarchitecture/MA-CLK.md#ip-sys-s07) (primary)

**요구사항** 지원 스트랩별 실제 기동 모드와 호스트가 읽은 장치 ID가 승인된 구성표에 일치한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-POWER` 전원과 클록 → `SS-CLK` 클록·식별 → `sys/S07`

공급 레일·기준 클록·기동 핀 조건을 지키고 전원 이상 때 경계를 격리한다. 기준 클록을 변환하고 리셋 후 스트랩과 장치 식별 정보를 고정한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_aon.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L132)
- implementation · [rtl/hbf/hbf_base_die.sv L43](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L43)

**세부 수용 조건** 0/1 통과

- `sys/S07/required` · **gap** · 모든 스트랩 조합과 예약값에서 리셋 전후 샘플과 부팅 경로를 확인한다.

**다음 조치 · 담당 제안 보드·PMIC·전원 검증** 현 RTL은 스트랩을 읽지만 기동 모드 선택까지 연결하지 않는다. 보완 후 지정 조건을 재검증한다.

## IP-sys-S08

**[sys/S08](../../index.html#sdd/sys/S08) · Measure junction temperature accurately**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-sys-S08](../trace/IP-sys-S08.md) → [V-sys-S08](../trace/V-sys-S08.md)

**Micro Architecture Planning** · [MA-THERM](../microarchitecture/MA-THERM.md#ip-sys-s08) (primary)

**요구사항** 0~105°C 동작 구간에서 베이스와 코어의 접합온도를 승인 오차 안에서 보고하고 IEEE 1500으로 읽을 수 있어야 한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-HEAT` 열 보호 → `SS-THERM` 온도 관리 → `sys/S08`

온도를 감시하고 임계값에 따라 성능을 제한하며 냉각 상실 시 장치를 안전한 상태로 전환한다. 센서 상태에 따라 채널별 제한 비율과 과열 경보를 제어한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_aon.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L132)
- implementation · [rtl/hbf/hbf_base_die.sv L51](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L51)

**세부 수용 조건** 0/1 통과

- `sys/S08/required` · **gap** · 온도 챔버에서 다이별 보정 기준과 호스트 판독값 및 최열점의 차이를 대조한다.

**다음 조치 · 담당 제안 열·전원 제어** 온도 코드 입력은 있다. 센서 보정 자료와 IEEE 1500 판독이 남았다. 보완 후 지정 조건을 재검증한다.

## IP-sys-S09

**[sys/S09](../../index.html#sdd/sys/S09) · Change the traffic rate at the right temperature**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-sys-S09](../trace/IP-sys-S09.md) → [V-sys-S09](../trace/V-sys-S09.md)

**Micro Architecture Planning** · [MA-THERM](../microarchitecture/MA-THERM.md#ip-sys-s09) (primary)

**요구사항** 정상·경량·심한 제한 상태가 온도 상승과 하강 문턱에 맞게 전환되고 모드별 허용 비트가 독립 동작한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-HEAT` 열 보호 → `SS-THERM` 온도 관리 → `sys/S09`

온도를 감시하고 임계값에 따라 성능을 제한하며 냉각 상실 시 장치를 안전한 상태로 전환한다. 센서 상태에 따라 채널별 제한 비율과 과열 경보를 제어한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 11건

- implementation · [rtl/hbf/hbf_therm.sv L105](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L105)
- implementation · [rtl/hbf/hbf_therm.sv L109](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L109)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)
- evidence · [results/hbf_boot_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json)

**세부 수용 조건** 5/5 통과

- `clause/heat_3330` · **pass** · Light and severe throttling can be switched off separately (TTTEMP bits 15 and 23).
- `clause/heat_4708` · **pass** · Normal, light, severe and shutdown follow the thresholds RTT, LTT and STT with hysteresis in both directions.
- `therm.by_hand` · **pass** · 문턱 근처 왕복 온도, 리셋값 및 런타임 비트 해제의 상태 궤적을 기준 상태기계와 대조한다.
- `therm.reset_values` · **pass** · 문턱 근처 왕복 온도, 리셋값 및 런타임 비트 해제의 상태 궤적을 기준 상태기계와 대조한다.
- `therm.states` · **pass** · 문턱 근처 왕복 온도, 리셋값 및 런타임 비트 해제의 상태 궤적을 기준 상태기계와 대조한다.

**다음 조치 · 담당 제안 열·전원 제어** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-sys-S10

**[sys/S10](../../index.html#sdd/sys/S10) · Keep the critical alarm active until it is safe to clear**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-sys-S10](../trace/IP-sys-S10.md) → [V-sys-S10](../trace/V-sys-S10.md)

**Micro Architecture Planning** · [MA-THERM](../microarchitecture/MA-THERM.md#ip-sys-s10) (primary)

**요구사항** 짧은 CATTRIP도 TMON.CES에 기록하고 호스트가 해제하거나 전원을 내리기 전에는 리셋해도 보존한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-HEAT` 열 보호 → `SS-THERM` 온도 관리 → `sys/S10`

온도를 감시하고 임계값에 따라 성능을 제한하며 냉각 상실 시 장치를 안전한 상태로 전환한다. 센서 상태에 따라 채널별 제한 비율과 과열 경보를 제어한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 6건

- implementation · [rtl/hbf/hbf_csr_regs.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L196)
- implementation · [rtl/hbf/hbf_therm.sv L113](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L113)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)
- evidence · [results/hbf_boot_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json)

**세부 수용 조건** 3/3 통과

- `boot.cattrip_stays` · **pass** · 짧은 펄스와 다양한 리셋 전후에 CES의 유지 및 명시적 해제를 확인한다.
- `clause/mmio_3137` · **pass** · TMON.CES stays 1 after a CATTRIP over every reset, until the host clears it or the power goes.
- `therm.by_hand` · **pass** · 짧은 펄스와 다양한 리셋 전후에 CES의 유지 및 명시적 해제를 확인한다.

**다음 조치 · 담당 제안 열·전원 제어** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-sys-S11

**[sys/S11](../../index.html#sdd/sys/S11) · Apply the configured thermal limits on time**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-sys-S11](../trace/IP-sys-S11.md) → [V-sys-S11](../trace/V-sys-S11.md)

**Micro Architecture Planning** · [MA-THERM](../microarchitecture/MA-THERM.md#ip-sys-s11) (primary)

**요구사항** 온도 제한기의 누산·출력 비율이 기준 계산과 같고 제어 주기 변경 중 이중 갱신이 발생하지 않는다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-HEAT` 열 보호 → `SS-THERM` 온도 관리 → `sys/S11`

온도를 감시하고 임계값에 따라 성능을 제한하며 냉각 상실 시 장치를 안전한 상태로 전환한다. 센서 상태에 따라 채널별 제한 비율과 과열 경보를 제어한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 2건

- implementation · [rtl/hbf/hbf_therm.sv L105](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L105)
- implementation · [rtl/hbf/hbf_therm.sv L150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L150)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 2/2 통과

- `therm.arithmetic` · **pass** · THPER 0~1,000 범위와 임의 온도·레지스터를 조합해 주기별 출력값을 비교한다.
- `therm.periods` · **pass** · THPER 0~1,000 범위와 임의 온도·레지스터를 조합해 주기별 출력값을 비교한다.

**다음 조치 · 담당 제안 열·전원 제어** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-sys-S12

**[sys/S12](../../index.html#sdd/sys/S12) · Rebalance traffic limits after a channel reset**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-sys-S12](../trace/IP-sys-S12.md) → [V-sys-S12](../trace/V-sys-S12.md)

**Micro Architecture Planning** · [MA-THERM](../microarchitecture/MA-THERM.md#ip-sys-s12) (primary)

**요구사항** 경량 제한 중 한 채널 리셋 후 벤치의 마지막 관찰 구간에서 최대·최소 할당 비율 차이가 0.02 미만이고 최고 온도가 100°C 미만이다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-HEAT` 열 보호 → `SS-THERM` 온도 관리 → `sys/S12`

온도를 감시하고 임계값에 따라 성능을 제한하며 냉각 상실 시 장치를 안전한 상태로 전환한다. 센서 상태에 따라 채널별 제한 비율과 과열 경보를 제어한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/hbf/hbf_therm.sv L150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L150)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 1/1 통과

- `therm.fair` · **pass** · 기준 열 모델에서 리셋 후 50 ms 간격의 여섯 구간을 관찰한다.

**다음 조치 · 담당 제안 열·전원 제어** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-sys-S13

**[sys/S13](../../index.html#sdd/sys/S13) · Shut down safely if cooling fails**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-sys-S13](../trace/IP-sys-S13.md) → [V-sys-S13](../trace/V-sys-S13.md)

**Micro Architecture Planning** · [MA-TRIP](../microarchitecture/MA-TRIP.md#ip-sys-s13) (primary)

**요구사항** 과열 경보 뒤에도 온도가 상승하면 트래픽이 안전하게 종료되고 호스트에서 링크 오류와 종료 원인을 식별할 수 있어야 한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-HEAT` 열 보호 → `SS-TRIP` 시스템 안전 종료 → `sys/S13`

온도를 감시하고 임계값에 따라 성능을 제한하며 냉각 상실 시 장치를 안전한 상태로 전환한다. 냉각 상실과 센서 고장에도 위험 상태를 방치하지 않는다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/hbf/hbf_aon.sv L193](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L193)
- implementation · [rtl/hbf/hbf_therm.sv L112](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L112)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 1/2 통과

- `sys/S13/required` · **gap** · 냉각 중단 중 다이별 온도·CATTRIP·기록 완료·링크 오류·종료 순서를 함께 측정한다.
- `therm.closed_loop` · **pass** · 냉각 중단 중 다이별 온도·CATTRIP·기록 완료·링크 오류·종료 순서를 함께 측정한다.

**다음 조치 · 담당 제안 열·전원 제어** 열 제어기 단독의 폐루프 결과만 있다. 호스트와 실제 적층까지 연결해야 한다. 보완 후 지정 조건을 재검증한다.

## IP-sys-S14

**[sys/S14](../../index.html#sdd/sys/S14) · Handle a missing or stale temperature reading**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-sys-S14](../trace/IP-sys-S14.md) → [V-sys-S14](../trace/V-sys-S14.md)

**Micro Architecture Planning** · [MA-TRIP](../microarchitecture/MA-TRIP.md#ip-sys-s14) (primary) · [MA-THERM](../microarchitecture/MA-THERM.md#ip-sys-s14) (shared)

**요구사항** 센서 단선·고정·만료가 과열을 숨기지 않으며 최대 안전 시간 내에 보수적인 제한 상태로 전환한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-HEAT` 열 보호 → `SS-TRIP` 시스템 안전 종료 → `sys/S14`

온도를 감시하고 임계값에 따라 성능을 제한하며 냉각 상실 시 장치를 안전한 상태로 전환한다. 냉각 상실과 센서 고장에도 위험 상태를 방치하지 않는다.

**Concept to GDS · shared** `ARD-STACK` 적층·전력·온도 → `SOC-HEAT` 열 보호 → `SS-THERM` 온도 관리 → `sys/S14`

온도를 감시하고 임계값에 따라 성능을 제한하며 냉각 상실 시 장치를 안전한 상태로 전환한다. 센서 상태에 따라 채널별 제한 비율과 과열 경보를 제어한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/hbf/hbf_aon.sv L183](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L183)
- implementation · [rtl/hbf/hbf_therm.sv L113](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L113)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 1/2 통과

- `sys/S14/required` · **gap** · 센서 고정값, 읽기 누락 및 주기 지연을 주입해 안전 시간 예산과 경보를 검증한다.
- `therm.slow_sensor` · **pass** · 센서 고정값, 읽기 누락 및 주기 지연을 주입해 안전 시간 예산과 경보를 검증한다.

**다음 조치 · 담당 제안 열·전원 제어** 샘플링 지연 관찰만 있다. 독립적인 센서 고장 진단이 필요하다. 보완 후 지정 조건을 재검증한다.

## IP-sys-S15

**[sys/S15](../../index.html#sdd/sys/S15) · Select one channel through the IEEE 1500 port**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S15](../trace/IP-sys-S15.md) → [V-sys-S15](../trace/V-sys-S15.md)

**Micro Architecture Planning** · [MA-TEST](../microarchitecture/MA-TEST.md#ip-sys-s15) (primary)

**요구사항** 14비트 WIR의 단일·절반·사분·전체 선택과 16개 WSO의 비트 순서가 표와 일치하고 비선택 채널에 부작용이 없어야 한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-DFT` 생산 검사와 자가 진단 → `SS-TEST` 테스트 접근 → `sys/S15`

검사 경로를 선택하고 대상 채널과 검사 범위를 제한하며 결과와 종료 상태를 보고한다. IEEE 1500 검사 명령을 선택하고 비대상 채널을 보호한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S15/required` · **gap** · 전 명령과 예약 코드, WRST_n 및 링크 클록 정지 조건에서 캡처·시프트·갱신을 확인한다.

**다음 조치 · 담당 제안 DFT·생산 테스트** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 내부 설계안에만 있다. 실제 테스트 포트는 미채택 상태다.

## IP-sys-S16

**[sys/S16](../../index.html#sdd/sys/S16) · Keep direct access locked**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S16](../trace/IP-sys-S16.md) → [V-sys-S16](../trace/V-sys-S16.md)

**Micro Architecture Planning** · [MA-ACCESS](../microarchitecture/MA-ACCESS.md#ip-sys-s16) (primary) · [MA-TEST](../microarchitecture/MA-TEST.md#ip-sys-s16) (shared)

**요구사항** LOCKOUT을 1로 쓴 후 리셋으로 해제할 수 없고 전원 제거 후에만 초기화된다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-TRUST` 현장 접근과 업데이트 → `SS-ACCESS` 현장 접근 → `sys/S16`

생산·운영 상태에 따라 디버그 권한을 통제하고 펌웨어 및 저장 데이터의 보호 정책을 적용한다. 잠금 이후 우회 경로를 차단하고 출하 후 디버그 권한을 제한한다.

**Concept to GDS · shared** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-DFT` 생산 검사와 자가 진단 → `SS-TEST` 테스트 접근 → `sys/S16`

검사 경로를 선택하고 대상 채널과 검사 범위를 제한하며 결과와 종료 상태를 보고한다. IEEE 1500 검사 명령을 선택하고 비대상 채널을 보호한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 3건

- implementation · [rtl/hbf/hbf_csr_regs.sv L252](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L252)
- implementation · [rtl/hbf/hbf_csr_regs.sv L253](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L253)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)
- evidence · [results/hbf_die_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json)

- `LOCKOUT` · +0x140 · W1S · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.

**세부 수용 조건** 1/1 통과

- `clause/mmio_3770` · **pass** · LOCKOUT, once written with 0x01, stays 1 over all resets, until the power goes.

**다음 조치 · 담당 제안 DFT·생산 테스트** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-sys-S17

**[sys/S17](../../index.html#sdd/sys/S17) · Block alternate paths when direct access is off**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S17](../trace/IP-sys-S17.md) → [V-sys-S17](../trace/V-sys-S17.md)

**Micro Architecture Planning** · [MA-ACCESS](../microarchitecture/MA-ACCESS.md#ip-sys-s17) (primary)

**요구사항** DA[12]가 낮거나 LOCKOUT이 활성인 동안 DA를 통한 명령·데이터 관측 및 쓰기 효과가 없어야 한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-TRUST` 현장 접근과 업데이트 → `SS-ACCESS` 현장 접근 → `sys/S17`

생산·운영 상태에 따라 디버그 권한을 통제하고 펌웨어 및 저장 데이터의 보호 정책을 적용한다. 잠금 이후 우회 경로를 차단하고 출하 후 디버그 권한을 제한한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_csr_regs.sv L253](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L253)

**세부 수용 조건** 0/1 통과

- `sys/S17/required` · **gap** · 지원 여부와 핀 종단을 확인하고 기동·리셋·정상 모드별 진입 시도와 외부 신호를 대조한다.

**다음 조치 · 담당 제안 DFT·생산 테스트** DA 미지원 방침을 실제 패드 연결과 함께 검증해야 한다. 보완 후 지정 조건을 재검증한다.

## IP-sys-S18

**[sys/S18](../../index.html#sdd/sys/S18) · Prevent a destructive self-test during normal use**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S18](../trace/IP-sys-S18.md) → [V-sys-S18](../trace/V-sys-S18.md)

**Micro Architecture Planning** · [MA-BIST](../microarchitecture/MA-BIST.md#ip-sys-s18) (primary)

**요구사항** 지원 BIST만 유휴 채널에서 시작한다. 일반 I/O가 진행 중이거나 다른 BIST가 실행 중이면 충돌 응답을 반환하고 데이터가 변경되지 않는다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-DFT` 생산 검사와 자가 진단 → `SS-BIST` 자가 진단 → `sys/S18`

검사 경로를 선택하고 대상 채널과 검사 범위를 제한하며 결과와 종료 상태를 보고한다. 파괴적 시험과 비파괴 검사를 구분하고 무응답 시 중단한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S18/required` · **gap** · ADMIN 0x07의 지원·미지원 타입과 경합·중단을 주입하고 일반 요청과 완료 통지를 대조한다.

**다음 조치 · 담당 제안 DFT·생산 테스트** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 현재 모든 타입을 거부하므로 실행 기능은 미구현이다.

## IP-sys-S19

**[sys/S19](../../index.html#sdd/sys/S19) · Limit a write test to its selected range**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S19](../trace/IP-sys-S19.md) → [V-sys-S19](../trace/V-sys-S19.md)

**Micro Architecture Planning** · [MA-BIST](../microarchitecture/MA-BIST.md#ip-sys-s19) (primary)

**요구사항** 허용된 블록에만 패턴을 기록하고 정상 ECC·스크램블 경로를 거쳐 판독한 후 실패 주소와 오류 수를 보고한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-DFT` 생산 검사와 자가 진단 → `SS-BIST` 자가 진단 → `sys/S19`

검사 경로를 선택하고 대상 채널과 검사 범위를 제한하며 결과와 종료 상태를 보고한다. 파괴적 시험과 비파괴 검사를 구분하고 무응답 시 중단한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S19/required` · **gap** · 블록 경계와 인접 보호 영역에 서로 다른 패턴을 배치해 잘못된 수정과 진단 누락을 검사한다.

**다음 조치 · 담당 제안 DFT·생산 테스트** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 어레이 경로와 연결되는 자가시험 엔진이 필요하다.

## IP-sys-S20

**[sys/S20](../../index.html#sdd/sys/S20) · Run a read-only health check**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S20](../trace/IP-sys-S20.md) → [V-sys-S20](../trace/V-sys-S20.md)

**Micro Architecture Planning** · [MA-BIST](../microarchitecture/MA-BIST.md#ip-sys-s20) (primary)

**요구사항** 읽기 검사 전후 매체 내용이 같고 64 B별 정정 셀 분포와 유실 페이지 수가 주입 내역과 일치한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-DFT` 생산 검사와 자가 진단 → `SS-BIST` 자가 진단 → `sys/S20`

검사 경로를 선택하고 대상 채널과 검사 범위를 제한하며 결과와 종료 상태를 보고한다. 파괴적 시험과 비파괴 검사를 구분하고 무응답 시 중단한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S20/required` · **gap** · 오류 단계별 분포를 심고 독립 통계와 원본 데이터를 대조한다.

**다음 조치 · 담당 제안 DFT·생산 테스트** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 기존 개별 ECC 시험과 제품 진단 기능을 구분했다.

## IP-sys-S21

**[sys/S21](../../index.html#sdd/sys/S21) · Recover from a self-test that stops responding**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S21](../trace/IP-sys-S21.md) → [V-sys-S21](../trace/V-sys-S21.md)

**Micro Architecture Planning** · [MA-BIST](../microarchitecture/MA-BIST.md#ip-sys-s21) (primary)

**요구사항** tBIST_MAX 초과 시 호스트가 중단·리셋 절차를 수행하며 재기동 후 정상 운용 모드로 복귀해야 한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-DFT` 생산 검사와 자가 진단 → `SS-BIST` 자가 진단 → `sys/S21`

검사 경로를 선택하고 대상 채널과 검사 범위를 제한하며 결과와 종료 상태를 보고한다. 파괴적 시험과 비파괴 검사를 구분하고 무응답 시 중단한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S21/required` · **gap** · 상태 응답 누락과 중간 전원 차단 후 정상 이미지 선택 및 후속 I/O를 검사한다.

**다음 조치 · 담당 제안 DFT·생산 테스트** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. tBIST_MAX와 상태 인코딩은 공급사 확정이 필요하다.

## IP-sys-S22

**[sys/S22](../../index.html#sdd/sys/S22) · Activate only a verified firmware image**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S22](../trace/IP-sys-S22.md) → [V-sys-S22](../trace/V-sys-S22.md)

**Micro Architecture Planning** · [MA-UPDATE](../microarchitecture/MA-UPDATE.md#ip-sys-s22) (primary)

**요구사항** 펌웨어 다운로드를 채택하면 손상·미확인 이미지나 전송 중단이 정상 이미지를 덮어쓰지 않아야 한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-TRUST` 현장 접근과 업데이트 → `SS-UPDATE` 제품 보호 → `sys/S22`

생산·운영 상태에 따라 디버그 권한을 통제하고 펌웨어 및 저장 데이터의 보호 정책을 적용한다. 펌웨어 갱신과 재기동 시 데이터 보호 기준을 준수한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**FW** boot · `python3 tools/context.py sys/S22 --full`

**세부 수용 조건** 0/1 통과

- `sys/S22/required` · **gap** · 유효·절단·순서 오류 이미지와 커밋 전후 리셋에서 기동 이미지 및 상태를 확인한다.

**다음 조치 · 담당 제안 보안·펌웨어** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 현재 설계는 다운로드를 보류했다. 적용 여부와 복구 정책을 먼저 결정해야 한다.

## IP-sys-S23

**[sys/S23](../../index.html#sdd/sys/S23) · Enforce the production debug policy**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S23](../trace/IP-sys-S23.md) → [V-sys-S23](../trace/V-sys-S23.md)

**Micro Architecture Planning** · [MA-ACCESS](../microarchitecture/MA-ACCESS.md#ip-sys-s23) (primary)

**요구사항** 양산·고객·반품 상태의 허가표에서 금지한 DA·스캔·진단 접근은 민감 데이터를 노출하지 않아야 한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-TRUST` 현장 접근과 업데이트 → `SS-ACCESS` 현장 접근 → `sys/S23`

생산·운영 상태에 따라 디버그 권한을 통제하고 펌웨어 및 저장 데이터의 보호 정책을 적용한다. 잠금 이후 우회 경로를 차단하고 출하 후 디버그 권한을 제한한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S23/required` · **gap** · 상태 전환과 리셋 전후에 허가표 전체를 시험하고 승인 및 감사 기록을 대조한다.

**다음 조치 · 담당 제안 보안·펌웨어** 상태 전환과 리셋 전후에 허가표 전체를 시험하고 승인 및 감사 기록을 대조한다.

## IP-sys-S24

**[sys/S24](../../index.html#sdd/sys/S24) · Protect model data when power is removed**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-sys-S24](../trace/IP-sys-S24.md) → [V-sys-S24](../trace/V-sys-S24.md)

**Micro Architecture Planning** · [MA-UPDATE](../microarchitecture/MA-UPDATE.md#ip-sys-s24) (primary)

**요구사항** 제품의 잔류 데이터 보호 방식을 명시하고 폐기·반품·재할당 전에 이전 모델과 사용자 데이터가 허용되지 않은 경로에 남지 않아야 한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-TRUST` 현장 접근과 업데이트 → `SS-UPDATE` 제품 보호 → `sys/S24`

생산·운영 상태에 따라 디버그 권한을 통제하고 펌웨어 및 저장 데이터의 보호 정책을 적용한다. 펌웨어 갱신과 재기동 시 데이터 보호 기준을 준수한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S24/required` · **gap** · 현장 반품 절차에서 교체 블록·예비 영역·버퍼를 포함한 삭제 및 접근 통제 기록을 검증한다.

**다음 조치 · 담당 제안 보안·펌웨어** 현장 반품 절차에서 교체 블록·예비 영역·버퍼를 포함한 삭제 및 접근 통제 기록을 검증한다.

## IP-sys-S25

**[sys/S25](../../index.html#sdd/sys/S25) · Use the correct ESD limits for each connection**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-sys-S25](../trace/IP-sys-S25.md) → [V-sys-S25](../trace/V-sys-S25.md)

**Micro Architecture Planning** · [MA-QUAL](../microarchitecture/MA-QUAL.md#ip-sys-s25) (primary)

**요구사항** 표 35에 따라 C2C는 인체모델 1,000 V와 소자대전모델 250 V, D2D는 소자대전모델 30 V의 지정 등급을 만족한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PACKAGE` 조립과 신뢰성 → `SS-QUAL` 양산 검증 → `sys/S25`

적층·조립 시 연결성과 소자 이력을 보존하고 전기·열·수명 한계를 확인한다. 보호 소자·선별 이력·신뢰성·최악 조건과 리비전 간 호환을 입증한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S25/required` · **gap** · 범프 종류와 보호망 목록을 대조하고 각 등급별 자격 시험 후 누설·기능 이상을 확인한다.

**다음 조치 · 담당 제안 패키지·물리 검증** 범프 종류와 보호망 목록을 대조하고 각 등급별 자격 시험 후 누설·기능 이상을 확인한다.

## IP-sys-S26

**[sys/S26](../../index.html#sdd/sys/S26) · Protect power bumps at the package boundary**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-sys-S26](../trace/IP-sys-S26.md) → [V-sys-S26](../trace/V-sys-S26.md)

**Micro Architecture Planning** · [MA-QUAL](../microarchitecture/MA-QUAL.md#ip-sys-s26) (primary)

**요구사항** 제품 사양이 요구하는 전원 범프용 외부 보호 다이오드가 PCB 또는 인터포저에 연결돼야 한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PACKAGE` 조립과 신뢰성 → `SS-QUAL` 양산 검증 → `sys/S26`

적층·조립 시 연결성과 소자 이력을 보존하고 전기·열·수명 한계를 확인한다. 보호 소자·선별 이력·신뢰성·최악 조건과 리비전 간 호환을 입증한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S26/required` · **gap** · 회로도·BOM·조립 넷리스트·정격·보호 시험 성적서를 서로 대조한다.

**다음 조치 · 담당 제안 패키지·물리 검증** 회로도·BOM·조립 넷리스트·정격·보호 시험 성적서를 서로 대조한다.

## IP-sys-S27

**[sys/S27](../../index.html#sdd/sys/S27) · Support reliability estimates with measurements**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-sys-S27](../trace/IP-sys-S27.md) → [V-sys-S27](../trace/V-sys-S27.md)

**Micro Architecture Planning** · [MA-QUAL](../microarchitecture/MA-QUAL.md#ip-sys-s27) (primary)

**요구사항** 표 33의 MTBF 2천만 시간과 AFR 0.04%에 대해 각 지표의 정의·반올림·관측 환경과 신뢰 한계를 문서화하여 충족을 입증한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PACKAGE` 조립과 신뢰성 → `SS-QUAL` 양산 검증 → `sys/S27`

적층·조립 시 연결성과 소자 이력을 보존하고 전기·열·수명 한계를 확인한다. 보호 소자·선별 이력·신뢰성·최악 조건과 리비전 간 호환을 입증한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S27/required` · **gap** · 시료 수, 누적 장치 시간, 고장 수 및 가속 인자를 독립 검토한다. 두 수치를 임의로 등치하지 않는다.

**다음 조치 · 담당 제안 패키지·물리 검증** 시료 수, 누적 장치 시간, 고장 수 및 가속 인자를 독립 검토한다. 두 수치를 임의로 등치하지 않는다.

## IP-sys-S28

**[sys/S28](../../index.html#sdd/sys/S28) · Trace each die through assembly**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-sys-S28](../trace/IP-sys-S28.md) → [V-sys-S28](../trace/V-sys-S28.md)

**Micro Architecture Planning** · [MA-QUAL](../microarchitecture/MA-QUAL.md#ip-sys-s28) (primary)

**요구사항** 모든 출하 스택에서 각 다이의 로트·위치·리비전과 적층 전후 검사 및 수리 이력을 추적할 수 있다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PACKAGE` 조립과 신뢰성 → `SS-QUAL` 양산 검증 → `sys/S28`

적층·조립 시 연결성과 소자 이력을 보존하고 전기·열·수명 한계를 확인한다. 보호 소자·선별 이력·신뢰성·최악 조건과 리비전 간 호환을 입증한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S28/required` · **gap** · 불량 다이 표본을 선택해 최종 패키지에서 웨이퍼 검사까지 역추적하고 누락·중복을 확인한다.

**다음 조치 · 담당 제안 패키지·물리 검증** 불량 다이 표본을 선택해 최종 패키지에서 웨이퍼 검사까지 역추적하고 누락·중복을 확인한다.

## IP-sys-S29

**[sys/S29](../../index.html#sdd/sys/S29) · Test the worst combined operating conditions**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-sys-S29](../trace/IP-sys-S29.md) → [V-sys-S29](../trace/V-sys-S29.md)

**Micro Architecture Planning** · [MA-QUAL](../microarchitecture/MA-QUAL.md#ip-sys-s29) (primary)

**요구사항** 두 계산 다이와 네 스택을 동시에 동작시켰을 때 전원 강하·열·타이밍이 모두 승인된 코너 안에 있어야 한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PACKAGE` 조립과 신뢰성 → `SS-QUAL` 양산 검증 → `sys/S29`

적층·조립 시 연결성과 소자 이력을 보존하고 전기·열·수명 한계를 확인한다. 보호 소자·선별 이력·신뢰성·최악 조건과 리비전 간 호환을 입증한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S29/required` · **gap** · 동일 워크로드의 전류, 적층 열 해석과 전압 강하 반영 STA를 동일한 설계 버전에 묶어 비교한다.

**다음 조치 · 담당 제안 패키지·물리 검증** 동일 워크로드의 전류, 적층 열 해석과 전압 강하 반영 STA를 동일한 설계 버전에 묶어 비교한다.

## IP-sys-S30

**[sys/S30](../../index.html#sdd/sys/S30) · Match the assembled package to the board**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-sys-S30](../trace/IP-sys-S30.md) → [V-sys-S30](../trace/V-sys-S30.md)

**Micro Architecture Planning** · [MA-QUAL](../microarchitecture/MA-QUAL.md#ip-sys-s30) (primary)

**요구사항** 모든 다이의 신호·전원·접지·미연결 핀에 대해 최종 레이아웃과 패키지 및 보드 넷리스트가 일치한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PACKAGE` 조립과 신뢰성 → `SS-QUAL` 양산 검증 → `sys/S30`

적층·조립 시 연결성과 소자 이력을 보존하고 전기·열·수명 한계를 확인한다. 보호 소자·선별 이력·신뢰성·최악 조건과 리비전 간 호환을 입증한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S30/required` · **gap** · 핀 교환과 열·행 반전을 인위적으로 넣어 검출하고 원본의 DRC·LVS 미해결 위반이 없음을 확인한다.

**다음 조치 · 담당 제안 패키지·물리 검증** 핀 교환과 열·행 반전을 인위적으로 넣어 검출하고 원본의 DRC·LVS 미해결 위반이 없음을 확인한다.

## IP-sys-S31

**[sys/S31](../../index.html#sdd/sys/S31) · Resolve pending DMA transfers after link loss**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S31](../trace/IP-sys-S31.md) → [V-sys-S31](../trace/V-sys-S31.md)

**Micro Architecture Planning** · [MA-DMA](../microarchitecture/MA-DMA.md#ip-sys-s31) (primary) · [MA-FAULT](../microarchitecture/MA-FAULT.md#ip-sys-s31) (shared) · [MA-HOST](../microarchitecture/MA-HOST.md#ip-sys-s31) (shared)

**요구사항** HBM에서 NAND로 복사하는 도중 링크 손실이 발생해도 요청이 한 번만 완료되거나 명시적으로 실패한다. 부분 페이지가 정상으로 공개되지 않는다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-RECOVER` 전송 장애 처리 → `SS-FAULT` 패키지 장애 복구 → `sys/S31`

링크 또는 플래시 경로를 잃으면 영향 범위를 식별하고 부분 데이터를 숨긴 채 재실행하거나 실패를 보고한다. 스택·채널별 오류와 부분 복사를 검출하고 요청을 단 한 번 종료한다.

**Concept to GDS · shared** `ARD-CONTROL` 제어와 장애 처리 → `SOC-EXEC` 호스트·CPU·스케줄링 → `SS-HOST` 호스트·DMA → `sys/S31`

컨트롤러가 호스트 요청을 받아 레코드를 제때 발행하고 결과와 백그라운드 복사를 관리한다. 호스트 요청과 로짓의 수명을 지키고 플래시 관리 전송을 수행한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/chan_dma.sv L192](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/chan_dma.sv#L192)

[링크 단절 시 DMA 완료 판정과 FW 처리 순서](../SDD-workflow.md#syss31)

- W15 · Write · 링크가 끊기면 복사를 한 번만 완료하거나 실패시키고 부분 페이지를 숨긴다. (gap)

**FW** dma, fault, write · `python3 tools/context.py sys/S31 --full`

- `DMA_DONE` · 0x3000002C · POP · 읽으면 유효한 완료 한 건이 제거된다. 한 번만 읽어 보관하고 IRQ 처리기 외의 모니터링에는 STATE를 쓴다.
- `DMA_ERR_CODE` · 0x30000034 · POP · 읽으면 오류 한 건이 제거된다. ERR_PAGE보다 먼저 읽지 않는다.
- `DMA_ERR_PAGE` · 0x30000030 · PEEK · 선두 오류를 소비하지 않고 조회한다. bit31이 1이면 값을 보관한 다음 ERR_CODE를 읽는다.
- `DMA_LOST` · 0x30000038 · W1C · 오류 보고가 빠진 채널을 저장한다. 처리할 마스크를 써서 지운 뒤 누락을 별도 처리한다.

**세부 수용 조건** 0/1 통과

- `sys/S31/required` · **gap** · 주소·데이터·응답 단계와 복구 리셋 길이를 교차하고 두 링크 동시 단절까지 원본·완료 수·진행 한계를 대조한다.

**다음 조치 · 담당 제안 시스템 통합·검증** 단일 경로 회복과 전체 패키지 동시 장애를 구분해야 한다. 보완 후 지정 조건을 재검증한다.

## IP-sys-S32

**[sys/S32](../../index.html#sdd/sys/S32) · Keep late responses away from reused IDs**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S32](../trace/IP-sys-S32.md) → [V-sys-S32](../trace/V-sys-S32.md)

**Micro Architecture Planning** · [MA-ID](../microarchitecture/MA-ID.md#ip-sys-s32) (primary) · [MA-ISSUE](../microarchitecture/MA-ISSUE.md#ip-sys-s32) (shared)

**요구사항** 타임아웃 뒤 도착한 응답이 다음 CPU 읽기의 응답으로 소비되지 않아야 한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-ORDER` 읽기·쓰기 일관성 → `SS-ID` 거래 ID 관리 → `sys/S32`

선행 쓰기가 끝난 뒤의 읽기는 새 값을 보고, 늦은 응답이 다른 요청에 귀속되지 않아야 한다. 늦은 응답과 스텝 경계에서 다시 할당한 ID가 섞이지 않게 한다.

**Concept to GDS · shared** `ARD-CONTROL` 제어와 장애 처리 → `SOC-EXEC` 호스트·CPU·스케줄링 → `SS-ISSUE` 타일 제어 → `sys/S32`

컨트롤러가 호스트 요청을 받아 레코드를 제때 발행하고 결과와 백그라운드 복사를 관리한다. 레코드를 미리 전송해 연산 중 제어 대기와 CPU 점유율을 제한한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/ctl_tile.sv L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ctl_tile.sv#L92)
- implementation · [rtl/soc/mesh_router.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mesh_router.sv#L160)

**FW** fault · `python3 tools/context.py sys/S32 --full`

- `PKT_ERR` · 0x200000E4 · W1C · 오류 원본을 복사한 뒤 관측한 비트만 1로 지운다. irq_pkt가 E_PKT를 기록한다.

**세부 수용 조건** 0/1 통과

- `sys/S32/required` · **gap** · 기한 직전·직후와 ID 순환 시점에서 응답을 지연시키고 잘못된 값·무통보 오류·영구 대기를 확인한다.

**다음 조치 · 담당 제안 시스템 통합·검증** 두 CPU에서 메시 지연과 리셋을 겹친 종단 시험이 필요하다. 보완 후 지정 조건을 재검증한다.

## IP-sys-S33

**[sys/S33](../../index.html#sdd/sys/S33) · Reuse group numbers only after a step ends**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S33](../trace/IP-sys-S33.md) → [V-sys-S33](../trace/V-sys-S33.md)

**Micro Architecture Planning** · [MA-ID](../microarchitecture/MA-ID.md#ip-sys-s33) (primary)

**요구사항** 이전 스텝의 그룹 읽기 반환과 다음 스텝에서 재사용한 번호의 데이터가 섞이지 않아야 한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-ORDER` 읽기·쓰기 일관성 → `SS-ID` 거래 ID 관리 → `sys/S33`

선행 쓰기가 끝난 뒤의 읽기는 새 값을 보고, 늦은 응답이 다른 요청에 귀속되지 않아야 한다. 늦은 응답과 스텝 경계에서 다시 할당한 ID가 섞이지 않게 한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/mem_node.sv L149](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_node.sv#L149)
- implementation · [sw/ctl/play.c L278](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L278)

**세부 수용 조건** 0/1 통과

- `sys/S33/required` · **gap** · 두 다이에서 마지막 반환을 지연하며 그룹 번호와 스텝을 순환시켜 정답과 수락·완료 수를 대조한다.

**다음 조치 · 담당 제안 시스템 통합·검증** 테이블 단위 축소 시험이 있다. RTL 스텝 경계와 전체 모델 형상은 미검증이다. 보완 후 지정 조건을 재검증한다.

## IP-sys-S34

**[sys/S34](../../index.html#sdd/sys/S34) · Isolate a failed stack**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S34](../trace/IP-sys-S34.md) → [V-sys-S34](../trace/V-sys-S34.md)

**Micro Architecture Planning** · [MA-FAULT](../microarchitecture/MA-FAULT.md#ip-sys-s34) (primary)

**요구사항** 한 스택을 격리했을 때 정상 스택의 무관한 요청은 완료되고 손실된 주소에 대한 요청은 명시된 복구 또는 실패 경로를 따른다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-RECOVER` 전송 장애 처리 → `SS-FAULT` 패키지 장애 복구 → `sys/S34`

링크 또는 플래시 경로를 잃으면 영향 범위를 식별하고 부분 데이터를 숨긴 채 재실행하거나 실패를 보고한다. 스택·채널별 오류와 부분 복사를 검출하고 요청을 단 한 번 종료한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_base_die.sv L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L19)
- implementation · [rtl/soc/mem_end.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L97)

**세부 수용 조건** 0/1 통과

- `sys/S34/required` · **gap** · 4개 중 하나씩 전원을 차단하는 상황을 모사하고 주소 재분배·처리량·교착·오염 여부를 확인한다.

**다음 조치 · 담당 제안 시스템 통합·검증** 제품의 축소 운전 허용 범위와 최대 복구 시간을 먼저 정해야 한다. 보완 후 지정 조건을 재검증한다.

## IP-sys-S35

**[sys/S35](../../index.html#sdd/sys/S35) · Carry errors back from all 64 channels**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S35](../trace/IP-sys-S35.md) → [V-sys-S35](../trace/V-sys-S35.md)

**Micro Architecture Planning** · [MA-FAULT](../microarchitecture/MA-FAULT.md#ip-sys-s35) (primary)

**요구사항** 각 채널에서 복구 불가 페이지를 주입하면 정확한 스택·채널·주소가 기록되고 잘못된 추론 결과가 성공으로 공개되지 않는다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-RECOVER` 전송 장애 처리 → `SS-FAULT` 패키지 장애 복구 → `sys/S35`

링크 또는 플래시 경로를 잃으면 영향 범위를 식별하고 부분 데이터를 숨긴 채 재실행하거나 실패를 보고한다. 스택·채널별 오류와 부분 복사를 검출하고 요청을 단 한 번 종료한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/eng_adapter.sv L121](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter.sv#L121)
- implementation · [sw/ctl/play.c L278](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L278)

**세부 수용 조건** 0/1 통과

- `sys/S35/required` · **gap** · 두 축소 모델에 대해 모든 채널에 순차 주입하고 스텝 재시도 결과와 기준 출력을 비교한다.

**다음 조치 · 담당 제안 시스템 통합·검증** 정상 통합 실행과 일부 결함 주입만으로 전 채널 오류 전파는 판정할 수 없다. 보완 후 지정 조건을 재검증한다.

## IP-sys-S36

**[sys/S36](../../index.html#sdd/sys/S36) · Keep every workload moving under mixed traffic**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S36](../trace/IP-sys-S36.md) → [V-sys-S36](../trace/V-sys-S36.md)

**Micro Architecture Planning** · [MA-MEM](../microarchitecture/MA-MEM.md#ip-sys-s36) (primary)

**요구사항** 정상 부하에서 CPU·DMA·계산 트래픽이 모두 승인된 꼬리 지연과 처리량 한계를 지키고 과부하에서도 영구 기아가 없어야 한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-MESH` 메모리·다이 간 전송 → `SS-MEM` 메모리 네트워크 → `sys/S36`

두 연산 다이의 메모리와 타일 사이에서 읽기·쓰기·합계를 동시에 전달하며 처리량과 지연 기준을 지킨다. HBM 포트와 네트워크의 양방향 부하에서 처리량과 지연 한계를 지킨다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/mem_node.sv L149](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_node.sv#L149)
- implementation · [rtl/soc/mesh_router.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mesh_router.sv#L160)

**세부 수용 조건** 0/1 통과

- `sys/S36/required` · **gap** · 혼합 부하와 온도 제한을 단계적으로 바꾸며 요청자별 최장 대기, P99, 누락 및 중복을 장시간 집계한다.

**다음 조치 · 담당 제안 시스템 통합·검증** 시스템 서비스 기준과 과부하 시험의 관찰 구간 합의가 필요하다. 보완 후 지정 조건을 재검증한다.

## IP-sys-S37

**[sys/S37](../../index.html#sdd/sys/S37) · Check every clock and reset crossing**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S37](../trace/IP-sys-S37.md) → [V-sys-S37](../trace/V-sys-S37.md)

**Micro Architecture Planning** · [MA-STA](../microarchitecture/MA-STA.md#ip-sys-s37) (primary)

**요구사항** 모든 비동기 경계의 데이터 일관성·리셋 해제·재수렴에 대해 미검토 위반이 없어야 한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PHYSICAL` 다이 구현과 타이밍 → `SS-STA` 클록·리셋 검증 → `sys/S37`

설계별 클록·면적·배선 한계를 만족하고 타일 간 클록과 리셋 도메인 경계를 검증한다. 위상 편차와 도메인 교차 및 합성 타이밍을 각각 점검한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_sync.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_sync.sv#L1)
- implementation · [rtl/hbf/hbf_sync_rst.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_sync_rst.sv#L1)
- implementation · [rtl/soc/gray_port.sv L83](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/gray_port.sv#L83)

**세부 수용 조건** 0/1 통과

- `sys/S37/required` · **gap** · 최종 넷리스트 CDC·RDC 분석과 독립 위상 변화, 클록 정지 및 복귀 시험을 대조한다.

**다음 조치 · 담당 제안 시스템 통합·검증** 동기화 모듈과 최종 배치의 전수 검토를 구분한다. 보완 후 지정 조건을 재검증한다.

## IP-sys-S38

**[sys/S38](../../index.html#sdd/sys/S38) · Identify incompatible hardware revisions**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-QUAL](../trace/SS-QUAL.md) → [IP-sys-S38](../trace/IP-sys-S38.md) → [V-sys-S38](../trace/V-sys-S38.md)

**Micro Architecture Planning** · [MA-QUAL](../microarchitecture/MA-QUAL.md#ip-sys-s38) (primary)

**요구사항** 지원하는 베이스·코어·계산 다이 리비전 조합만 기동하며 비호환 조합은 첫 쓰기 전에 진단 가능하게 중단한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PACKAGE` 조립과 신뢰성 → `SS-QUAL` 양산 검증 → `sys/S38`

적층·조립 시 연결성과 소자 이력을 보존하고 전기·열·수명 한계를 확인한다. 보호 소자·선별 이력·신뢰성·최악 조건과 리비전 간 호환을 입증한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `sys/S38/required` · **gap** · 지원 버전 행렬에서 호환·비호환·미상 장치를 각각 대입하고 기능 협상과 차단 기록을 확인한다.

**다음 조치 · 담당 제안 시스템 통합·검증** 지원 버전 행렬에서 호환·비호환·미상 장치를 각각 대입하고 기능 협상과 차단 기록을 확인한다.
