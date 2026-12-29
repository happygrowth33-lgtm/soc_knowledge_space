# TSV · SDD

[All domains](../SDD.md) · [판정 기준](../SDD-workflow.md)

The first path belongs to Knowledge Space. Concept to GDS allocations follow when linked. Linked files and historical runs are evidence for review. Approval is recorded separately.

## IP-tsv-T01

**[tsv/T01](../../index.html#sdd/tsv/T01) · Preserve bit order through the stack**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T01](../trace/IP-tsv-T01.md) → [V-tsv-T01](../trace/V-tsv-T01.md)

**Micro Architecture Planning** · [MA-TSV-DATA](../microarchitecture/MA-TSV-DATA.md#ip-tsv-t01) (primary) · [MA-CORE](../microarchitecture/MA-CORE.md#ip-tsv-t01) (shared) · [MA-READ-SENSE](../microarchitecture/MA-READ-SENSE.md#ip-tsv-t01) (shared) · [MA-WR-PROG](../microarchitecture/MA-WR-PROG.md#ip-tsv-t01) (shared)

**요구사항** 4단 디지털 체인에서 두 코어 경로의 송수신 1,152비트와 플레인·beat 태그가 정확한 방향과 순서로 전달된다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-DATA` 수직 신호 전달 → `tsv/T01`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 두 코어 경로의 데이터·명령·리셋을 분리한다.

**Concept to GDS · shared** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-CMD` NAND 명령 제어 → `SS-CORE` 코어 인터페이스 → `tsv/T01`

각 플레인의 점유 상태와 코어 경로를 구분해 읽기·프로그램·소거를 한 번씩만 발행하고 결과를 회수한다. 코어의 형상과 주소 범위 및 모델별 핀 계약을 지킨다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-SENSE` NAND 읽기 → `tsv/T01`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 캐시 미스의 센스를 예약하고 센스 완료와 읽기 데이터 인출을 분리한다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-PROG` NAND 프로그램 → `tsv/T01`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 미소거·불완전 페이지를 차단하고 블록 순서에 맞는 완성 페이지에만 프로그램을 발행한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/hbf/hbf_die_chain.sv L75](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L75)
- implementation · [rtl/hbf/hbf_die_chain.sv L87](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L87)
- implementation · [rtl/hbf/hbf_die_pins.sv L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L66)
- implementation · [rtl/hbf/hbf_die_pins.sv L74](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L74)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

- W08 · Write · 두 코어 경로의 디지털 전단에서 양방향 1,152비트의 순서와 값을 보존한다. (pass)

**세부 수용 조건** 1/1 통과

- `vertical.walking` · **pass** · 각 비트를 1과 0으로 순회시키고 독립 오프셋으로 두 방향을 동시에 구동해 4단 지연 후 전수 비교한다.

**다음 조치 · 담당 제안 다이 인터페이스 RTL** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-tsv-T02

**[tsv/T02](../../index.html#sdd/tsv/T02) · Keep a stalled command intact**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T02](../trace/IP-tsv-T02.md) → [V-tsv-T02](../trace/V-tsv-T02.md)

**Micro Architecture Planning** · [MA-TSV-DATA](../microarchitecture/MA-TSV-DATA.md#ip-tsv-t02) (primary) · [MA-COMMAND](../microarchitecture/MA-COMMAND.md#ip-tsv-t02) (shared)

**요구사항** 각 코어 경로의 ready가 따로 정지해도 수락된 명령의 값·순서가 유지되며 해제 후 누락·중복이 없어야 한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-DATA` 수직 신호 전달 → `tsv/T02`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 두 코어 경로의 데이터·명령·리셋을 분리한다.

**Concept to GDS · shared** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-CMD` NAND 명령 제어 → `SS-COMMAND` 플래시 명령 중재 → `tsv/T02`

각 플레인의 점유 상태와 코어 경로를 구분해 읽기·프로그램·소거를 한 번씩만 발행하고 결과를 회수한다. 플레인 점유와 역압을 반영해 명령의 필드·횟수·진행 한도를 지킨다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/hbf/hbf_die_chain.sv L103](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L103)
- implementation · [rtl/hbf/hbf_die_pins.sv L61](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L61)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

- R06 · Read · 수직 연결의 디지털 전단에서 명령이 정체되어도 필드와 횟수가 보존된다. (pass)

**세부 수용 조건** 1/1 통과

- `vertical.stalls` · **pass** · 고정 시드의 독립 정체를 1,200사이클 주입하고 두 큐의 비움과 단계별 상태를 비교한다.

**다음 조치 · 담당 제안 다이 인터페이스 RTL** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-tsv-T03

**[tsv/T03](../../index.html#sdd/tsv/T03) · Reset one path without disturbing another**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T03](../trace/IP-tsv-T03.md) → [V-tsv-T03](../trace/V-tsv-T03.md)

**Micro Architecture Planning** · [MA-TSV-DATA](../microarchitecture/MA-TSV-DATA.md#ip-tsv-t03) (primary) · [MA-START](../microarchitecture/MA-START.md#ip-tsv-t03) (shared)

**요구사항** 코어 경로 0 리셋 중 해당 valid와 idle은 비활성이고 경로 1의 명령·플레인 상태·데이터에 오류가 없어야 한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-DATA` 수직 신호 전달 → `tsv/T03`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 두 코어 경로의 데이터·명령·리셋을 분리한다.

**Concept to GDS · shared** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-START` 기동·리셋 → `tsv/T03`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 코어 초기화와 링크 READY를 구분하고 재설정 범위를 격리한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 1건

- implementation · [rtl/hbf/hbf_die_chain.sv L94](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L94)
- implementation · [rtl/hbf/hbf_die_chain.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L97)
- implementation · [rtl/hbf/hbf_die_pins.sv L64](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L64)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

**세부 수용 조건** 1/1 통과

- `vertical.reset` · **pass** · 두 경로의 동시 트래픽 중 경로 0을 6사이클 리셋하고 복귀 후 다시 양쪽 큐를 확인한다.

**다음 조치 · 담당 제안 다이 인터페이스 RTL** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-tsv-T04

**[tsv/T04](../../index.html#sdd/tsv/T04) · Locate a failed vertical wire**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T04](../trace/IP-tsv-T04.md) → [V-tsv-T04](../trace/V-tsv-T04.md)

**Micro Architecture Planning** · [MA-TSV-DIAG](../microarchitecture/MA-TSV-DIAG.md#ip-tsv-t04) (primary)

**요구사항** 필수 신호선의 단일 불량을 검출하고 스택·채널·방향·그룹·선 번호로 위치를 특정할 수 있어야 한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-DIAG` 불량 진단 → `tsv/T04`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 단선·브리지·간헐 고장 위치를 양단 검사로 판별한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_die_chain.sv L102](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L102)
- implementation · [rtl/hbf/hbf_die_pins.sv L61](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L61)

**세부 수용 조건** 0/1 통과

- `tsv/T04/required` · **gap** · 공급사 선번표와 주입 위치 및 검출 목록을 대조한다. 정상 표본의 오검출도 집계한다.

**다음 조치 · 담당 제안 TSV 검사·DFT** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 기존 체인은 레지스터와 FIFO만 제공한다. 실제 TSV 결함 검출기가 필요하다.

## IP-tsv-T05

**[tsv/T05](../../index.html#sdd/tsv/T05) · Detect open and stuck wires**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T05](../trace/IP-tsv-T05.md) → [V-tsv-T05](../trace/V-tsv-T05.md)

**Micro Architecture Planning** · [MA-TSV-DIAG](../microarchitecture/MA-TSV-DIAG.md#ip-tsv-t05) (primary)

**요구사항** 명령·주소·데이터·상태 각 선의 open, stuck-at-0, stuck-at-1을 지정 패턴으로 검출한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-DIAG` 불량 진단 → `tsv/T05`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 단선·브리지·간헐 고장 위치를 양단 검사로 판별한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T05/required` · **gap** · 양방향 walking 1·0을 적용하고 각 위치의 고장을 하나씩 주입해 검출 누락을 확인한다.

**다음 조치 · 담당 제안 TSV 검사·DFT** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 정상 RTL의 비트 전달 시험에는 물리 결함이 주입되지 않았다.

## IP-tsv-T06

**[tsv/T06](../../index.html#sdd/tsv/T06) · Detect shorts between neighboring wires**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T06](../trace/IP-tsv-T06.md) → [V-tsv-T06](../trace/V-tsv-T06.md)

**Micro Architecture Planning** · [MA-TSV-DIAG](../microarchitecture/MA-TSV-DIAG.md#ip-tsv-t06) (primary)

**요구사항** 인접선 단락 시 영향을 받은 두 선을 기록하고 정상으로 판정하지 않는다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-DIAG` 불량 진단 → `tsv/T06`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 단선·브리지·간헐 고장 위치를 양단 검사로 판별한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T06/required` · **gap** · 인접 물리 좌표와 그룹 경계쌍을 골라 상보 패턴으로 브리지 모델을 구동한다.

**다음 조치 · 담당 제안 TSV 검사·DFT** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 실제 인접선 목록과 단락 모델이 필요하다.

## IP-tsv-T07

**[tsv/T07](../../index.html#sdd/tsv/T07) · Catch faults that appear intermittently**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T07](../trace/IP-tsv-T07.md) → [V-tsv-T07](../trace/V-tsv-T07.md)

**Micro Architecture Planning** · [MA-TSV-DIAG](../microarchitecture/MA-TSV-DIAG.md#ip-tsv-t07) (primary)

**요구사항** 1,000비트당 1비트 오류를 넣는 약한 선을 승인된 관찰 길이와 통계적 검출 확률 내에서 판별한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-DIAG` 불량 진단 → `tsv/T07`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 단선·브리지·간헐 고장 위치를 양단 검사로 판별한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T07/required` · **gap** · 다중 시드에서 탐지 지연·미탐률·오탐률의 신뢰구간을 산출하고 제품 한계와 비교한다.

**다음 조치 · 담당 제안 TSV 검사·DFT** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 주입 빈도는 내부 설계안이다. 양산 판정 시간과 확률 기준은 미정이다.

## IP-tsv-T08

**[tsv/T08](../../index.html#sdd/tsv/T08) · Keep diagnostics available after a control fault**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T08](../trace/IP-tsv-T08.md) → [V-tsv-T08](../trace/V-tsv-T08.md)

**Micro Architecture Planning** · [MA-TSV-DIAG](../microarchitecture/MA-TSV-DIAG.md#ip-tsv-t08) (primary)

**요구사항** 복제한 테스트 모드 제어선 중 한 선이 고장 나도 진단을 시작하거나 안전하게 오류 종료해야 한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-DIAG` 불량 진단 → `tsv/T08`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 단선·브리지·간헐 고장 위치를 양단 검사로 판별한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T08/required` · **gap** · 각 사본을 고정하고 모드 진입·복귀 및 결과 오류를 관찰한다.

**다음 조치 · 담당 제안 TSV 검사·DFT** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 테스트 모드 제어선과 상호 점검 로직이 없다.

## IP-tsv-T09

**[tsv/T09](../../index.html#sdd/tsv/T09) · Test each core die with a loopback**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-TSV](../trace/SS-TSV.md) → [IP-tsv-T09](../trace/IP-tsv-T09.md) → [V-tsv-T09](../trace/V-tsv-T09.md)

**Micro Architecture Planning** · [MA-TSV-DIAG](../microarchitecture/MA-TSV-DIAG.md#ip-tsv-t09) (primary)

**요구사항** 진단 모드에서 코어가 받은 패턴을 올바른 경로로 반환하며 정상 매체 동작을 유발하지 않는다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-DIAG` 불량 진단 → `tsv/T09`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 단선·브리지·간헐 고장 위치를 양단 검사로 판별한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T09/required` · **gap** · 고유 패턴과 의사난수 패턴을 교차 전송하고 송수신 비교기 및 어레이 명령을 동시에 감시한다.

**다음 조치 · 담당 제안 TSV 검사·DFT** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 코어 다이 측 루프백 래퍼가 필요하다.

## IP-tsv-T10

**[tsv/T10](../../index.html#sdd/tsv/T10) · Match each broken wire to a spare**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T10](../trace/IP-tsv-T10.md) → [V-tsv-T10](../trace/V-tsv-T10.md)

**Micro Architecture Planning** · [MA-TSV-REPAIR](../microarchitecture/MA-TSV-REPAIR.md#ip-tsv-t10) (primary)

**요구사항** 수리 가능 불량은 정상 예비 경로로 우회하며 활성 신호 간 중복 매핑과 누락이 없어야 한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-REPAIR` 예비선 복구 → `tsv/T10`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 결함과 예비선의 대응을 양단에 원자적으로 적용하고 복구 불가 그룹을 격리한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_die_chain.sv L102](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_chain.sv#L102)

**세부 수용 조건** 0/1 통과

- `tsv/T10/required` · **gap** · 코어와 베이스가 사용하는 선번표를 독립적으로 추출하고 각 비트의 연결을 비교한다.

**다음 조치 · 담당 제안 베이스·코어 공동 설계** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 활성 신호 경로만 존재한다. 예비선 선택기와 매핑 표는 미구현이다.

## IP-tsv-T11

**[tsv/T11](../../index.html#sdd/tsv/T11) · Evaluate one spare for every 32 signals**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T11](../trace/IP-tsv-T11.md) → [V-tsv-T11](../trace/V-tsv-T11.md)

**Micro Architecture Planning** · [MA-TSV-REPAIR](../microarchitecture/MA-TSV-REPAIR.md#ip-tsv-t11) (primary) · [MA-BOND](../microarchitecture/MA-BOND.md#ip-tsv-t11) (shared)

**요구사항** 내부 32+1 안을 채택하면 방향·코어 채널별 그룹과 마지막 불완전 그룹에 예비선이 하나씩 있어야 한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-REPAIR` 예비선 복구 → `tsv/T11`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 결함과 예비선의 대응을 양단에 원자적으로 적용하고 복구 불가 그룹을 격리한다.

**Concept to GDS · shared** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PACKAGE` 조립과 신뢰성 → `SS-BOND` 적층 조립 → `tsv/T11`

적층·조립 시 연결성과 소자 이력을 보존하고 전기·열·수명 한계를 확인한다. 적층 순서와 타이밍·전류·응력·열 사이클 및 수율을 확인한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_base_die.sv L88](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L88)
- implementation · [rtl/hbf/hbf_base_die.sv L107](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L107)

**세부 수용 조건** 0/1 통과

- `tsv/T11/required` · **gap** · 공급사 좌표표와 양단 넷리스트로 그룹 크기, 마지막 그룹, 예비선 수 및 독립성을 검사한다.

**다음 조치 · 담당 제안 베이스·코어 공동 설계** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 내부 제안이며 OCP에서 정한 선 개수가 아니다. 실제 본딩 맵은 미확정이다.

## IP-tsv-T12

**[tsv/T12](../../index.html#sdd/tsv/T12) · Apply the same repair at both ends**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T12](../trace/IP-tsv-T12.md) → [V-tsv-T12](../trace/V-tsv-T12.md)

**Micro Architecture Planning** · [MA-TSV-REPAIR](../microarchitecture/MA-TSV-REPAIR.md#ip-tsv-t12) (primary)

**요구사항** 결함 전의 선은 제자리를 사용하고 이후부터 하나씩 이동한다. 양단 복원 결과가 모든 비트에서 같아야 한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-REPAIR` 예비선 복구 → `tsv/T12`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 결함과 예비선의 대응을 양단에 원자적으로 적용하고 복구 불가 그룹을 격리한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T12/required` · **gap** · 첫·중간·마지막·예비선 고장을 각각 넣고 정상·복구 패턴을 양방향으로 비교한다.

**다음 조치 · 담당 제안 베이스·코어 공동 설계** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 수신 역변환과 송신 선택기 모두 필요하다.

## IP-tsv-T13

**[tsv/T13](../../index.html#sdd/tsv/T13) · Stop safely when a group runs out of spares**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T13](../trace/IP-tsv-T13.md) → [V-tsv-T13](../trace/V-tsv-T13.md)

**Micro Architecture Planning** · [MA-TSV-REPAIR](../microarchitecture/MA-TSV-REPAIR.md#ip-tsv-t13) (primary)

**요구사항** 한 그룹의 가용 예비 수를 넘기면 복구 불가를 명시하고 대상 채널을 fatal로 격리한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-REPAIR` 예비선 복구 → `tsv/T13`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 결함과 예비선의 대응을 양단에 원자적으로 적용하고 복구 불가 그룹을 격리한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T13/required` · **gap** · 동일 그룹의 모든 두 결함 조합을 주입하고 다른 정상 채널의 진행과 차단 상태를 확인한다.

**다음 조치 · 담당 제안 베이스·코어 공동 설계** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 일반적인 fatal 신호만으로 TSV 복구 불가 처리를 인정하지 않는다.

## IP-tsv-T14

**[tsv/T14](../../index.html#sdd/tsv/T14) · Repair independent groups in parallel**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T14](../trace/IP-tsv-T14.md) → [V-tsv-T14](../trace/V-tsv-T14.md)

**Micro Architecture Planning** · [MA-TSV-REPAIR](../microarchitecture/MA-TSV-REPAIR.md#ip-tsv-t14) (primary)

**요구사항** 모든 그룹에 각각 한 개의 고장이 있어도 동시에 복구할 수 있고 정상 그룹의 매핑은 바뀌지 않는다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-REPAIR` 예비선 복구 → `tsv/T14`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 결함과 예비선의 대응을 양단에 원자적으로 적용하고 복구 불가 그룹을 격리한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T14/required` · **gap** · 방향·채널·그룹을 교차한 다중 결함표와 최종 선번표를 대조한다.

**다음 조치 · 담당 제안 베이스·코어 공동 설계** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 단일 그룹의 참조 계산만으로 동시 하드웨어 복구는 판단할 수 없다.

## IP-tsv-T15

**[tsv/T15](../../index.html#sdd/tsv/T15) · Load the repair map before normal traffic**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T15](../trace/IP-tsv-T15.md) → [V-tsv-T15](../trace/V-tsv-T15.md)

**Micro Architecture Planning** · [MA-TSV-REPAIR](../microarchitecture/MA-TSV-REPAIR.md#ip-tsv-t15) (primary)

**요구사항** 기동 때마다 TSV 검사 및 복구 표 적용이 완료된 후에만 첫 OP_RESET과 NAND 접근을 허용한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-REPAIR` 예비선 복구 → `tsv/T15`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 결함과 예비선의 대응을 양단에 원자적으로 적용하고 복구 불가 그룹을 격리한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_boot.sv L390](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L390)

**세부 수용 조건** 0/1 통과

- `tsv/T15/required` · **gap** · 일부 불량 채널의 첫 핀 명령과 매핑 유효 시각을 기록하고 잘못된 사본을 주입한다.

**다음 조치 · 담당 제안 베이스·코어 공동 설계** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. NAND 표와 분리된 초기 매핑 로드 경로가 필요하다.

## IP-tsv-T16

**[tsv/T16](../../index.html#sdd/tsv/T16) · Read the repair map even when a path has failed**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T16](../trace/IP-tsv-T16.md) → [V-tsv-T16](../trace/V-tsv-T16.md)

**Micro Architecture Planning** · [MA-TSV-REPAIR](../microarchitecture/MA-TSV-REPAIR.md#ip-tsv-t16) (primary) · [MA-TABLE](../microarchitecture/MA-TABLE.md#ip-tsv-t16) (shared)

**요구사항** TSV가 망가져 일반 NAND 표를 읽지 못해도 복구 표를 확보하거나 안전하게 기동을 중지한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-REPAIR` 예비선 복구 → `tsv/T16`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 결함과 예비선의 대응을 양단에 원자적으로 적용하고 복구 불가 그룹을 격리한다.

**Concept to GDS · shared** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-TABLE` 영속 테이블 → `tsv/T16`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 기동 시 최신 유효 사본을 선택하고 손상·중단된 사본을 배제한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_boot.sv L393](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L393)

**세부 수용 조건** 0/1 통과

- `tsv/T16/required` · **gap** · 복구 표가 놓인 경로를 먼저 끊고 독립 부트 경로나 재진단으로 유한 시간 내 종료하는지 확인한다.

**다음 조치 · 담당 제안 베이스·코어 공동 설계** 복구 표가 놓인 경로를 먼저 끊고 독립 부트 경로나 재진단으로 유한 시간 내 종료하는지 확인한다.

## IP-tsv-T17

**[tsv/T17](../../index.html#sdd/tsv/T17) · Keep a valid repair map through an interrupted update**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T17](../trace/IP-tsv-T17.md) → [V-tsv-T17](../trace/V-tsv-T17.md)

**Micro Architecture Planning** · [MA-TSV-REPAIR](../microarchitecture/MA-TSV-REPAIR.md#ip-tsv-t17) (primary)

**요구사항** 양단 갱신 도중 리셋·전원 상실이 일어나면 동일 세대로 복귀하거나 채널을 차단한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-REPAIR` 예비선 복구 → `tsv/T17`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 결함과 예비선의 대응을 양단에 원자적으로 적용하고 복구 불가 그룹을 격리한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T17/required` · **gap** · 준비·커밋·재개 단계별로 중단하고 양단 버전·유효성·첫 전송의 일치를 검사한다.

**다음 조치 · 담당 제안 베이스·코어 공동 설계** 준비·커밋·재개 단계별로 중단하고 양단 버전·유효성·첫 전송의 일치를 검사한다.

## IP-tsv-T18

**[tsv/T18](../../index.html#sdd/tsv/T18) · Meet timing after rerouting a damaged wire**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T18](../trace/IP-tsv-T18.md) → [V-tsv-T18](../trace/V-tsv-T18.md)

**Micro Architecture Planning** · [MA-TSV-REPAIR](../microarchitecture/MA-TSV-REPAIR.md#ip-tsv-t18) (primary)

**요구사항** 내부 목표인 1 GHz에서 예비선 경로까지 타이밍을 만족하고 모든 그룹 단일 불량 조건에서 채널당 192 GB/s를 유지한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-REPAIR` 예비선 복구 → `tsv/T18`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 결함과 예비선의 대응을 양단에 원자적으로 적용하고 복구 불가 그룹을 격리한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_die_pins.sv L58](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L58)

**세부 수용 조건** 0/1 통과

- `tsv/T18/required` · **gap** · 복구 전후 7 nm 추정 면적, 추출 지연, 전 채널 유효 데이터량과 오류 수를 같은 부하에서 비교한다.

**다음 조치 · 담당 제안 베이스·코어 공동 설계** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 무복구 경로의 성능과 디지털 시뮬레이션 주기는 이 조건을 입증하지 않는다.

## IP-tsv-T19

**[tsv/T19](../../index.html#sdd/tsv/T19) · Report which repairs the hardware supports**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T19](../trace/IP-tsv-T19.md) → [V-tsv-T19](../trace/V-tsv-T19.md)

**Micro Architecture Planning** · [MA-TSV-ADMIN](../microarchitecture/MA-TSV-ADMIN.md#ip-tsv-t19) (primary)

**요구사항** IEEE 1500 명령 0x19로 코어 TSV의 수리 자원 유무를 정확히 조회한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-ADMIN` 복구 관리 → `tsv/T19`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 수리 능력과 자체 수리 결과를 조회하고 진단 절차를 공유한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T19/required` · **gap** · 정상·자원 없음·소진 상태에서 문서화한 필드와 하드웨어 결과를 대조한다.

**다음 조치 · 담당 제안 IEEE 1500·관리 펌웨어** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 표 32의 길이 TBD는 임의로 고정하지 않았다.

## IP-tsv-T20

**[tsv/T20](../../index.html#sdd/tsv/T20) · Run a self-repair request**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T20](../trace/IP-tsv-T20.md) → [V-tsv-T20](../trace/V-tsv-T20.md)

**Micro Architecture Planning** · [MA-TSV-ADMIN](../microarchitecture/MA-TSV-ADMIN.md#ip-tsv-t20) (primary)

**요구사항** 0x1A 명령이 선택한 채널에만 TSV 자가 수리를 수행하며 정상 트래픽과 충돌하지 않아야 한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-ADMIN` 복구 관리 → `tsv/T20`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 수리 능력과 자체 수리 결과를 조회하고 진단 절차를 공유한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T20/required` · **gap** · 단일·복수 채널 선택과 동작 중 재요청을 넣어 수리 대상을 검증한다.

**다음 조치 · 담당 제안 IEEE 1500·관리 펌웨어** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 실제 IEEE 1500 명령 처리기가 필요하다.

## IP-tsv-T21

**[tsv/T21](../../index.html#sdd/tsv/T21) · Report the result of each repair**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T21](../trace/IP-tsv-T21.md) → [V-tsv-T21](../trace/V-tsv-T21.md)

**Micro Architecture Planning** · [MA-TSV-ADMIN](../microarchitecture/MA-TSV-ADMIN.md#ip-tsv-t21) (primary)

**요구사항** 0x1B 명령으로 직전 수리의 결과를 조회하고 성공·부분 실패·자원 부족을 구별한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-ADMIN` 복구 관리 → `tsv/T21`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 수리 능력과 자체 수리 결과를 조회하고 진단 절차를 공유한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T21/required` · **gap** · 서로 다른 두 번의 수리를 수행하고 새 결과와 이전 결과의 혼선을 확인한다.

**다음 조치 · 담당 제안 IEEE 1500·관리 펌웨어** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. 결과 길이와 세부 인코딩은 공급사 확정이 필요하다.

## IP-tsv-T22

**[tsv/T22](../../index.html#sdd/tsv/T22) · Keep diagnostic results consistent**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-tsv-T22](../trace/IP-tsv-T22.md) → [V-tsv-T22](../trace/V-tsv-T22.md)

**Micro Architecture Planning** · [MA-TSV-ADMIN](../microarchitecture/MA-TSV-ADMIN.md#ip-tsv-t22) (primary) · [MA-BIST](../microarchitecture/MA-BIST.md#ip-tsv-t22) (shared) · [MA-TSV-DIAG](../microarchitecture/MA-TSV-DIAG.md#ip-tsv-t22) (shared)

**요구사항** 기동, BIST type 1과 SELF_REP가 같은 결함표에 대해 모순 없는 결과를 내며 동시에 두 엔진이 구동되지 않는다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-ADMIN` 복구 관리 → `tsv/T22`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 수리 능력과 자체 수리 결과를 조회하고 진단 절차를 공유한다.

**Concept to GDS · shared** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-DFT` 생산 검사와 자가 진단 → `SS-BIST` 자가 진단 → `tsv/T22`

검사 경로를 선택하고 대상 채널과 검사 범위를 제한하며 결과와 종료 상태를 보고한다. 파괴적 시험과 비파괴 검사를 구분하고 무응답 시 중단한다.

**Concept to GDS · shared** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-DIAG` 불량 진단 → `tsv/T22`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 단선·브리지·간헐 고장 위치를 양단 검사로 판별한다.

**구현** absent · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T22/required` · **gap** · 진입 방식별 단독 및 경합 시험에서 엔진 점유와 종료 결과를 대조한다.

**다음 조치 · 담당 제안 IEEE 1500·관리 펌웨어** 기능 채택과 담당 IP를 확정하고 설계 계약을 작성한다. ADMIN 거절 시험은 TSV 진단 실행을 증명하지 않는다.

## IP-tsv-T23

**[tsv/T23](../../index.html#sdd/tsv/T23) · Check die order and mirrored connections**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-tsv-T23](../trace/IP-tsv-T23.md) → [V-tsv-T23](../trace/V-tsv-T23.md)

**Micro Architecture Planning** · [MA-BOND](../microarchitecture/MA-BOND.md#ip-tsv-t23) (primary) · [MA-QUAL](../microarchitecture/MA-QUAL.md#ip-tsv-t23) (shared)

**요구사항** 모든 적층 경계의 좌표 변환 후 신호·전원·접지 연결이 양단 넷리스트와 일치하고 단락·단선이 없어야 한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PACKAGE` 조립과 신뢰성 → `SS-BOND` 적층 조립 → `tsv/T23`

적층·조립 시 연결성과 소자 이력을 보존하고 전기·열·수명 한계를 확인한다. 적층 순서와 타이밍·전류·응력·열 사이클 및 수율을 확인한다.

**Concept to GDS · shared** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PACKAGE` 조립과 신뢰성 → `SS-QUAL` 양산 검증 → `tsv/T23`

적층·조립 시 연결성과 소자 이력을 보존하고 전기·열·수명 한계를 확인한다. 보호 소자·선별 이력·신뢰성·최악 조건과 리비전 간 호환을 입증한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_base_die.sv L88](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L88)

**세부 수용 조건** 0/1 통과

- `tsv/T23/required` · **gap** · 층별 원점, 회전, 반전, 피치, 패드 소유권을 적용해 접속표와 조립 LVS를 대조한다.

**다음 조치 · 담당 제안 패키지·공정·SI** 층별 원점, 회전, 반전, 피치, 패드 소유권을 적용해 접속표와 조립 LVS를 대조한다.

## IP-tsv-T24

**[tsv/T24](../../index.html#sdd/tsv/T24) · Meet the vertical link timing and noise limits**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-tsv-T24](../trace/IP-tsv-T24.md) → [V-tsv-T24](../trace/V-tsv-T24.md)

**Micro Architecture Planning** · [MA-BOND](../microarchitecture/MA-BOND.md#ip-tsv-t24) (primary)

**요구사항** 최악 적층 RC 및 동시 전환 조건에서 설정·유지 시간과 잡음 여유가 승인 한계를 만족해야 한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PACKAGE` 조립과 신뢰성 → `SS-BOND` 적층 조립 → `tsv/T24`

적층·조립 시 연결성과 소자 이력을 보존하고 전기·열·수명 한계를 확인한다. 적층 순서와 타이밍·전류·응력·열 사이클 및 수율을 확인한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf/hbf_die_pins.sv L5](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_die_pins.sv#L5)

**세부 수용 조건** 0/1 통과

- `tsv/T24/required` · **gap** · 추출 기생값에 인접선 반대 방향 토글과 예비선 최장 경로를 적용해 PVT별 여유를 보고한다.

**다음 조치 · 담당 제안 패키지·공정·SI** 추출 기생값에 인접선 반대 방향 토글과 예비선 최장 경로를 적용해 PVT별 여유를 보고한다.

## IP-tsv-T25

**[tsv/T25](../../index.html#sdd/tsv/T25) · Provide enough power and ground connections**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-tsv-T25](../trace/IP-tsv-T25.md) → [V-tsv-T25](../trace/V-tsv-T25.md)

**Micro Architecture Planning** · [MA-BOND](../microarchitecture/MA-BOND.md#ip-tsv-t25) (primary)

**요구사항** 최악 부하와 허용 결함에서 전원 강하, 귀환 전류, 각 접속부의 전류 밀도가 실제 공정 한계를 넘지 않는다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PACKAGE` 조립과 신뢰성 → `SS-BOND` 적층 조립 → `tsv/T25`

적층·조립 시 연결성과 소자 이력을 보존하고 전기·열·수명 한계를 확인한다. 적층 순서와 타이밍·전류·응력·열 사이클 및 수율을 확인한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T25/required` · **gap** · 전 채널 동시 프로그램과 센스 스텝에서 DC·동적 전원망 및 전자이동 검토를 수행한다.

**다음 조치 · 담당 제안 패키지·공정·SI** 전 채널 동시 프로그램과 센스 스텝에서 DC·동적 전원망 및 전자이동 검토를 수행한다.

## IP-tsv-T26

**[tsv/T26](../../index.html#sdd/tsv/T26) · Protect sensitive structures near the bonds**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-tsv-T26](../trace/IP-tsv-T26.md) → [V-tsv-T26](../trace/V-tsv-T26.md)

**Micro Architecture Planning** · [MA-BOND](../microarchitecture/MA-BOND.md#ip-tsv-t26) (primary)

**요구사항** 공정 지정 금지영역과 본딩 오차를 적용해도 모든 활성·예비 위치에서 이격·겹침 규칙을 만족한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PACKAGE` 조립과 신뢰성 → `SS-BOND` 적층 조립 → `tsv/T26`

적층·조립 시 연결성과 소자 이력을 보존하고 전기·열·수명 한계를 확인한다. 적층 순서와 타이밍·전류·응력·열 사이클 및 수율을 확인한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T26/required` · **gap** · 제작사 설계 규칙과 실측 정렬 분포로 레이아웃 및 조립 단면을 검사한다.

**다음 조치 · 담당 제안 패키지·공정·SI** 제작사 설계 규칙과 실측 정렬 분포로 레이아웃 및 조립 단면을 검사한다.

## IP-tsv-T27

**[tsv/T27](../../index.html#sdd/tsv/T27) · Keep connections intact through thermal cycling**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-tsv-T27](../trace/IP-tsv-T27.md) → [V-tsv-T27](../trace/V-tsv-T27.md)

**Micro Architecture Planning** · [MA-BOND](../microarchitecture/MA-BOND.md#ip-tsv-t27) (primary)

**요구사항** 승인된 열·습도·수명 스트레스 후 층별 저항 변화와 신규 결함 수가 승인 한계 안이어야 한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PACKAGE` 조립과 신뢰성 → `SS-BOND` 적층 조립 → `tsv/T27`

적층·조립 시 연결성과 소자 이력을 보존하고 전기·열·수명 한계를 확인한다. 적층 순서와 타이밍·전류·응력·열 사이클 및 수율을 확인한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T27/required` · **gap** · 공정별 데이지체인 시료를 전후 비교하고 응력 후 수리 잔량과 불량 위치를 보고한다.

**다음 조치 · 담당 제안 패키지·공정·SI** 공정별 데이지체인 시료를 전후 비교하고 응력 후 수리 잔량과 불량 위치를 보고한다.

## IP-tsv-T28

**[tsv/T28](../../index.html#sdd/tsv/T28) · Estimate how spare wires affect stack yield**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-tsv-T28](../trace/IP-tsv-T28.md) → [V-tsv-T28](../trace/V-tsv-T28.md)

**Micro Architecture Planning** · [MA-BOND](../microarchitecture/MA-BOND.md#ip-tsv-t28) (primary)

**요구사항** 측정된 군집 결함 분포를 반영한 적층 후 수리 가능 수율의 하한이 제품 목표를 충족한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PACKAGE` 조립과 신뢰성 → `SS-BOND` 적층 조립 → `tsv/T28`

적층·조립 시 연결성과 소자 이력을 보존하고 전기·열·수명 한계를 확인한다. 적층 순서와 타이밍·전류·응력·열 사이클 및 수율을 확인한다.

**구현** unknown · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

**세부 수용 조건** 0/1 통과

- `tsv/T28/required` · **gap** · 웨이퍼·다이·스택별 불량 지도에 예비 정책을 재생하고 실제 양산 로트 결과와 대조한다.

**다음 조치 · 담당 제안 패키지·공정·SI** 웨이퍼·다이·스택별 불량 지도에 예비 정책을 재생하고 실제 양산 로트 결과와 대조한다.
