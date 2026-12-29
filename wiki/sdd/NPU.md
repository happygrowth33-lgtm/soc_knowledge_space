# NPU · SDD

[All domains](../SDD.md) · [판정 기준](../SDD-workflow.md)

The first path belongs to Knowledge Space. Concept to GDS allocations follow when linked. Linked files and historical runs are evidence for review. Approval is recorded separately.

## IP-npu-R1

**[npu/R1](../../index.html#sdd/npu/R1) · Feed the expert engines at full speed**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-EXEC](../trace/SS-EXEC.md) → [IP-npu-R1](../trace/IP-npu-R1.md) → [V-npu-R1](../trace/V-npu-R1.md)

**Micro Architecture Planning** · [MA-WEIGHT](../microarchitecture/MA-WEIGHT.md#ip-npu-r1) (primary)

**요구사항** 메시 연결 전후를 동일 형상으로 짝지어 4채널·32행에서 M4 ≥191.5, V4.1-Flash ≥191.3 GB/s/채널을 확인한다. M4의 96개 전문가 기준을 먼저 일치시킨다.

**Concept to GDS · primary** `ARD-COMPUTE` 공통 추론 아키텍처 → `SOC-FEED` 가중치 공급 → `SS-WEIGHT` 가중치 이동 → `npu/R1`

전문가 엔진에 가중치를 공급하고 HBM 링 전송률과 모델별 플래시 활용률을 각각 평가한다. 네트워크를 포함한 전문가 엔진과 링의 유효 공급률을 유지한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/engine/expert_engine.sv L146](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/engine/expert_engine.sv#L146)
- implementation · [rtl/soc/eng_adapter.sv L121](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter.sv#L121)

**세부 수용 조건** 0/2 통과

- `SOC.L21` · **gap** · 네트워크가 있는 4채널·32행 엔진에서 M4 채널당 유효 대역폭을 동일 조건의 네트워크 없는 기준 이상으로 유지한다. 기준값은 191.5 GB/s이며 전문가 수부터 대조한다.
- `SOC.L21~2` · **gap** · 같은 구성에서 V4.1-Flash의 채널당 유효 대역폭은 기준 191.3 GB/s 이상이어야 한다.

**다음 조치 · 담당 제안 가중치 이동** 저장된 대역폭은 메시 추가 전의 기준입니다. 같은 형상에서 메시 유무를 짝지어 비교해야 합니다. · 메시 연결 전후를 동일 형상으로 짝지어 4채널·32행에서 M4 ≥191.5, V4.1-Flash ≥191.3 GB/s/채널을 확인한다. M4의 96개 전문가 기준을 먼저 일치시킨다.

## IP-npu-R10

**[npu/R10](../../index.html#sdd/npu/R10) · Keep the slowest block reads within budget**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R10](../trace/IP-npu-R10.md) → [V-npu-R10](../trace/V-npu-R10.md)

**Micro Architecture Planning** · [MA-MEM](../microarchitecture/MA-MEM.md#ip-npu-r10) (primary)

**요구사항** 4 KiB 반환 지연의 99백분위수는 어텐션 ≤600, 행렬 ≤400, 최대 링 경합 ≤1800사이클이다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-MESH` 메모리·다이 간 전송 → `SS-MEM` 메모리 네트워크 → `npu/R10`

두 연산 다이의 메모리와 타일 사이에서 읽기·쓰기·합계를 동시에 전달하며 처리량과 지연 기준을 지킨다. HBM 포트와 네트워크의 양방향 부하에서 처리량과 지연 한계를 지킨다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/mem_end.sv L75](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L75)
- implementation · [rtl/soc/mem_node.sv L134](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_node.sv#L134)
- implementation · [rtl/soc/mem_port.sv L111](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_port.sv#L111)

**세부 수용 조건** 0/3 통과

- `SOC.L29~5` · **gap** · 링 트래픽이 없을 때 어텐션용 4 KiB 블록의 99%가 600사이클 이내에 돌아와야 한다.
- `SOC.L29~6` · **gap** · 같은 조건에서 행렬용 블록의 99%가 400사이클 이내에 돌아와야 한다.
- `SOC.L29~7` · **gap** · 링 경합, 반 다이당 가중치 목록 8개, 32블록 선행 조건에서 99%가 1,800사이클 이내에 돌아와야 한다.

**다음 조치 · 담당 제안 메모리 네트워크** 어텐션·행렬·링 경합별 4 KiB 블록의 99백분위 지연 분포가 필요합니다. · 4 KiB 반환 지연의 99백분위수는 어텐션 ≤600, 행렬 ≤400, 최대 링 경합 ≤1800사이클이다.

## IP-npu-R11

**[npu/R11](../../index.html#sdd/npu/R11) · Sustain simultaneous HBM reads and writes**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R11](../trace/IP-npu-R11.md) → [V-npu-R11](../trace/V-npu-R11.md)

**Micro Architecture Planning** · [MA-MEM](../microarchitecture/MA-MEM.md#ip-npu-r11) (primary)

**요구사항** 단순 HBM을 각 방향 30단으로 연결하고 같은 구간에 읽기 ≥200 GB/s와 쓰기 ≥60 GB/s를 동시 달성한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-MESH` 메모리·다이 간 전송 → `SS-MEM` 메모리 네트워크 → `npu/R11`

두 연산 다이의 메모리와 타일 사이에서 읽기·쓰기·합계를 동시에 전달하며 처리량과 지연 기준을 지킨다. HBM 포트와 네트워크의 양방향 부하에서 처리량과 지연 한계를 지킨다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/mem_end.sv L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L76)
- implementation · [rtl/soc/mem_end.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L97)
- implementation · [rtl/soc/mem_port.sv L107](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_port.sv#L107)

**세부 수용 조건** 0/1 통과

- `SOC.L30` · **gap** · 단순 HBM과 방향별 30단을 연결하고 200 GB/s를 읽는 동안 네트워크 쓰기 60 GB/s 이상을 유지한다.

**다음 조치 · 담당 제안 메모리 네트워크** 컨트롤러 단독 기준입니다. 30단 레지스터와 단순 메모리 조건에서 200 GB/s 읽기 중 60 GB/s 쓰기를 측정해야 합니다. · 단순 HBM을 각 방향 30단으로 연결하고 같은 구간에 읽기 ≥200 GB/s와 쓰기 ≥60 GB/s를 동시 달성한다.

## IP-npu-R12

**[npu/R12](../../index.html#sdd/npu/R12) · Transfer data both ways between compute dies**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R12](../trace/IP-npu-R12.md) → [V-npu-R12](../trace/V-npu-R12.md)

**Micro Architecture Planning** · [MA-BRIDGE](../microarchitecture/MA-BRIDGE.md#ip-npu-r12) (primary)

**요구사항** 두 계산 다이가 동시에 양방향 전송할 때 방향별 256 B 워드 ≥230 GB/s와 64 B 패킷 ≥180 GB/s를 만족한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-MESH` 메모리·다이 간 전송 → `SS-BRIDGE` 다이 간 브리지 → `npu/R12`

두 연산 다이의 메모리와 타일 사이에서 읽기·쓰기·합계를 동시에 전달하며 처리량과 지연 기준을 지킨다. 반대편 다이에 메모리 데이터와 활성값·합계를 전달한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/bridge.sv L94](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/bridge.sv#L94)
- implementation · [rtl/soc/bridge_memory.sv L40](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/bridge_memory.sv#L40)
- implementation · [rtl/soc/bridge_small.sv L39](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/bridge_small.sv#L39)

**세부 수용 조건** 0/2 통과

- `SOC.L31` · **gap** · 다이 사이에서 256 B 워드를 각 방향 230 GB/s 이상으로 보낸다.
- `SOC.L31~2` · **gap** · 다이 사이에서 64 B 패킷을 각 방향 180 GB/s 이상으로 보낸다.

**다음 조치 · 담당 제안 다이 간 브리지** 패킷 전달과 손상 트래픽 재전송을 확인했습니다. 양방향 230·180 GB/s 동시 달성은 별도 측정 대상입니다. · 두 계산 다이가 동시에 양방향 전송할 때 방향별 256 B 워드 ≥230 GB/s와 64 B 패킷 ≥180 GB/s를 만족한다.

## IP-npu-R13

**[npu/R13](../../index.html#sdd/npu/R13) · Deliver activations and partial sums on time**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R13](../trace/IP-npu-R13.md) → [V-npu-R13](../trace/V-npu-R13.md)

**Micro Architecture Planning** · [MA-BRIDGE](../microarchitecture/MA-BRIDGE.md#ip-npu-r13) (primary)

**요구사항** 각 라인당 64 B 패킷 1개/사이클, 엔진당 활성값 128개/사이클, 각 스택에서 두 다이로 동시 28 GB/s, 요청당 필드 2개 이상을 확인한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-MESH` 메모리·다이 간 전송 → `SS-BRIDGE` 다이 간 브리지 → `npu/R13`

두 연산 다이의 메모리와 타일 사이에서 읽기·쓰기·합계를 동시에 전달하며 처리량과 지연 기준을 지킨다. 반대편 다이에 메모리 데이터와 활성값·합계를 전달한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/eng_adapter.sv L121](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter.sv#L121)
- implementation · [rtl/soc/eng_adapter_sum.sv L55](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter_sum.sv#L55)
- implementation · [rtl/soc/mesh_router.sv L178](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mesh_router.sv#L178)

**세부 수용 조건** 0/4 통과

- `SOC.L31~3` · **gap** · 각 라인이 사이클당 64 B 패킷 하나를 전달한다.
- `SOC.L31~4` · **gap** · 각 엔진에 사이클당 활성값 128개를 전달한다.
- `SOC.L31~5` · **gap** · 스택마다 두 다이에 동시에 합계 데이터 28 GB/s를 전달한다.
- `SOC.L31~6` · **gap** · 각 요청 패킷에 필드를 두 개 이상 넣을 수 있어야 한다.

**다음 조치 · 담당 제안 다이 간 브리지** 컨트롤러 반환 경로와 모델 계산이 있습니다. 모든 스택에서 두 다이로 동시에 전송할 때의 속도가 필요합니다. · 각 라인당 64 B 패킷 1개/사이클, 엔진당 활성값 128개/사이클, 각 스택에서 두 다이로 동시 28 GB/s, 요청당 필드 2개 이상을 확인한다.

## IP-npu-R14

**[npu/R14](../../index.html#sdd/npu/R14) · Avoid idle cycles between expert layers**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R14](../trace/IP-npu-R14.md) → [V-npu-R14](../trace/V-npu-R14.md)

**Micro Architecture Planning** · [MA-ISSUE](../microarchitecture/MA-ISSUE.md#ip-npu-r14) (primary)

**요구사항** 레이어 레코드가 8.5 µs 먼저 도착하면 레이어 경계 제어 유휴가 0사이클이고 지연 도착 시 오동작 없이 기다린다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-EXEC` 호스트·CPU·스케줄링 → `SS-ISSUE` 타일 제어 → `npu/R14`

컨트롤러가 호스트 요청을 받아 레코드를 제때 발행하고 결과와 백그라운드 복사를 관리한다. 레코드를 미리 전송해 연산 중 제어 대기와 CPU 점유율을 제한한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/eng_adapter_rec.sv L119](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter_rec.sv#L119)
- implementation · [rtl/soc/eng_adapter_rec.sv L153](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter_rec.sv#L153)
- implementation · [sw/ctl/play.c L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L66)

**FW** play · `python3 tools/context.py npu/R14 --full`

- `TX_TAKE` · 0x200000DC · CMD · HBM 창의 워드를 송신 버퍼로 가져온다. 전송 정체를 고려한다.
- `TX_XM` · 0x20000048 · RW · 수신할 타일 열을 선택한다.
- `TX_YM` · 0x2000004C · RW · 수신할 타일 행을 선택한다.

**세부 수용 조건** 0/2 통과

- `SOC.L32` · **gap** · 8.5 μs 먼저 레이어 레코드를 주면 레이어 사이에 제어 대기가 없어야 한다.
- `SOC.L32~2` · **gap** · 레이어 레코드가 늦으면 엔진은 도착할 때까지 기다려야 한다.

**다음 조치 · 담당 제안 타일 제어** 8.5 µs 선행 발행과 지연 도착 시의 대기 동작을 계수한 결과를 연결해야 합니다. · 레이어 레코드가 8.5 µs 먼저 도착하면 레이어 경계 제어 유휴가 0사이클이고 지연 도착 시 오동작 없이 기다린다.

## IP-npu-R15

**[npu/R15](../../index.html#sdd/npu/R15) · Keep attention tiles busy between jobs**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R15](../trace/IP-npu-R15.md) → [V-npu-R15](../trace/V-npu-R15.md)

**Micro Architecture Planning** · [MA-ISSUE](../microarchitecture/MA-ISSUE.md#ip-npu-r15) (primary)

**요구사항** 타일 레코드가 600사이클 선행하면 작업 사이 제어 유휴 0사이클이며 지연 시 작업을 중복하거나 건너뛰지 않는다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-EXEC` 호스트·CPU·스케줄링 → `SS-ISSUE` 타일 제어 → `npu/R15`

컨트롤러가 호스트 요청을 받아 레코드를 제때 발행하고 결과와 백그라운드 복사를 관리한다. 레코드를 미리 전송해 연산 중 제어 대기와 CPU 점유율을 제한한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/attn/attn_tile.sv L20](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/attn/attn_tile.sv#L20)
- implementation · [sw/ctl/play.c L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L66)
- implementation · [tb/soc/distributed/compute_slice.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tb/soc/distributed/compute_slice.sv#L1)

**FW** play · `python3 tools/context.py npu/R15 --full`

**세부 수용 조건** 0/2 통과

- `SOC.L32~3` · **gap** · 타일 레코드를 600사이클 먼저 주면 작업 사이에 제어 대기가 없어야 한다.
- `SOC.L32~4` · **gap** · 늦은 타일 레코드는 도착할 때까지 기다려야 한다.

**다음 조치 · 담당 제안 타일 제어** 어텐션 계산 블록은 있지만 통합 데모에서 타일 작업 발행 일부는 하네스가 담당한다. 보완 후 지정 조건을 재검증한다.

## IP-npu-R16

**[npu/R16](../../index.html#sdd/npu/R16) · Give the control CPU enough time to issue work**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R16](../trace/IP-npu-R16.md) → [V-npu-R16](../trace/V-npu-R16.md)

**Micro Architecture Planning** · [MA-ISSUE](../microarchitecture/MA-ISSUE.md#ip-npu-r16) (primary)

**요구사항** 2 ns 클록에서 레코드별 전송 최댓값 ≤150사이클, 같은 작업 구간의 컨트롤러 점유율 ≤50%를 함께 측정한다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-EXEC` 호스트·CPU·스케줄링 → `SS-ISSUE` 타일 제어 → `npu/R16`

컨트롤러가 호스트 요청을 받아 레코드를 제때 발행하고 결과와 백그라운드 복사를 관리한다. 레코드를 미리 전송해 연산 중 제어 대기와 CPU 점유율을 제한한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/ctl_tile.sv L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ctl_tile.sv#L92)
- implementation · [sw/ctl/play.c L33](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L33)
- implementation · [sw/ctl/play.c L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L66)

**FW** boot, mail, play · `python3 tools/context.py npu/R16 --full`

- `COUNTER` · 0x23000000 · RW · 카운터 0은 항상 0이다. 나머지 카운터는 16비트이며 쓰기로 초기화할 수 있다.
- `PKT_ROOMQ` · 0x200000E8 · RW · 송신 공간 상태를 조회할 큐를 고른다.
- `PKT_WATCH` · 0x200000E0 · RW · 완료 카운터와 비교 기준을 지정한다.
- `PLACES` · 0x20000800 · RO · 좌표별 공간을 확인한다. 존재하지 않는 타일 접근은 오류다.
- `RX` · 0x20000080 · RO · 이벤트 데이터 16워드를 확인한다. RX_COUNT 쓰기 전에 읽는다.
- `RX_COUNT` · 0x200000CC · RO/POP · 읽기는 사건 수 조회다. 데이터를 읽은 뒤 0을 쓰면 선두 사건이 소비된다.
- `RX_EXTRA` · 0x200000C0 · RO · 이벤트의 추가 두 워드를 확인한다.
- `RX_HEAD` · 0x200000C8 · RO · 현재 이벤트의 종류와 주소. 먼저 RX_COUNT로 수신 여부를 확인한다.
- `SOFT_IRQ` · 0x02040000 · RW · 호스트가 깨울 때 1, 처리기는 0으로 해제한다.
- `SYS_CONF` · 0x03000004 · RO · PKT 지원 여부와 이 CPU에 연결된 스택 수를 읽는다.
- `SYS_ID` · 0x03000000 · RO · 컨트롤러 식별값 CTL과 버전을 확인한다.
- `SYS_IRQ` · 0x0300001C · RO · 고속 인터럽트와 UART·타이머·소프트웨어 인터럽트 상태를 조회한다.
- `SYS_RESTART` · 0x0300000C · RW/W1C · 정확히 1을 쓰면 재시작한다. 원인 비트는 1을 써서 지운다.
- `SYS_SCRATCH` · 0x03000008 · RW · ROM 기동 모드에 따라 호스트와 핸드셰이크용으로 쓴다.
- `TIMECMP_HI` · 0x02044004 · RW · 마지막에 상위 비교값을 확정한다. FW 타이머 주기는 500,000사이클이다.
- `TIMECMP_LO` · 0x02044000 · RW · 상위 워드를 모두 1로 둔 뒤 하위 비교값을 쓴다.
- `TIME_HI` · 0x0204BFFC · RW · 상위·하위·상위 순으로 읽어 상위가 바뀌면 재시도한다.
- `TIME_LO` · 0x0204BFF8 · RW · 64비트 시간의 하위 값이다. 읽기 중 자리올림을 고려한다.
- `TX` · 0x20000000 · RW · 패킷 데이터 16워드. 전원 인가 직후 FW가 추가 워드까지 초기화한다.
- `TX_EXTRA` · 0x20000040 · RW · 두 개의 추가 송신 워드. TX(16), TX(17)과 같은 위치다.
- `TX_SEND` · 0x20000050 · CMD · 송신을 발행한다. 불법 명령과 정체 시의 오류를 확인한다.
- `TX_STATE` · 0x20000054 · RO · 송신 대기와 큐 여유를 확인한다.
- `UART_DATA` · 0x03001000 · FIFO · 읽으면 수신한 바이트를 하나 소비한다. 쓰기 전 송신 여유를 확인한다.
- `UART_DIV` · 0x03001008 · RW · 비트당 클록 수는 최소 4다. 32비트 쓰기를 사용한다.
- `UART_IRQ` · 0x0300100C · RW · 수신 자료와 송신 여유 인터럽트를 개별 설정한다.
- `UART_STATE` · 0x03001004 · RO/W1C · 상태를 저장한 뒤 오류 비트만 1로 지운다. bit8은 수신 유실, bit9는 송신 유실, bit10은 정지 비트 오류다.
- `WD_FEED` · 0x03000014 · RW · 읽으면 현재 카운터가 나온다. 0x600D를 써야 갱신된다.
- `WD_LIMIT` · 0x03000010 · RW · 감시 주기를 사이클로 설정한다. 0은 감시를 끈다.
- `WD_STATE` · 0x03000018 · W1C · 첫 만료는 NMI, 다음 만료는 외부 정지 요청이다. 지우기 전 값을 보존한다.
- `box.arg` · 0x1001FC10 · u32 · 명령별 인자 4워드. cmd 전에 기록한다.
- `box.autorun` · 0x1001FC08 · u32 · 기동 시 BOX_AUTO 0x4F545541이면 대기 중인 명령을 실행한다.
- `box.barks` · 0x1001FC78 · u32 · the watchdog had to call the program
- `box.behind` · 0x1001FC6C · u32 · superblocks that wait
- `box.blocks` · 0x1001FC5C · u32 · wishes for a rewrite, superblocks done, pages written, planes done again, windows opened
- `box.cmd` · 0x1001FC0C · u32 · 인자 기록 후 마지막에 쓴다. 0은 접수 또는 대기다. 완료는 done으로 확인한다.
- `box.done` · 0x1001FC24 · u32 · 처리 완료 횟수다. 제출 전의 값과 비교한다.
- `box.drops` · 0x1001FC74 · u32 · heat interrupts, READY has fallen
- `box.fault` · 0x1001FC80 · fault_t · the last 16, number n at n mod 16
- `box.good` · 0x1001FC34 · u32 · steps finished; played again
- `box.hot` · 0x1001FC70 · u32 · heat interrupts, READY has fallen
- `box.late` · 0x1001FC4C · u32 · cycles from the end of the last step until the first record of this one was begun
- `box.magic` · 0x1001FC00 · u32 · BOX_MAGIC 0x31584F42를 확인한다.
- `box.n_faults` · 0x1001FC7C · u32 · 누적 장애 수다. 최근 16건의 순환 로그와 함께 읽는다.
- `box.pages` · 0x1001FC60 · u32 · wishes for a rewrite, superblocks done, pages written, planes done again, windows opened
- `box.records` · 0x1001FC3C · u32 · records sent; times a record had to wait for places
- `box.redone` · 0x1001FC64 · u32 · wishes for a rewrite, superblocks done, pages written, planes done again, windows opened
- `box.repeated` · 0x1001FC38 · u32 · steps finished; played again
- `box.result` · 0x1001FC28 · u32 · 완료 후 E_*를 확인한다. 0이면 성공이다.
- `box.state` · 0x1001FC20 · u32 · 제어기 상태 B_*
- `box.step` · 0x1001FC30 · u32 · number of the step for the patches: every step that was played counts, repeated ones too
- `box.step_cycles` · 0x1001FC44 · u32 · last step, longest step, in cycles of the controller
- `box.step_worst` · 0x1001FC48 · u32 · last step, longest step, in cycles of the controller
- `box.stop` · 0x1001FC2C · u32 · the host writes 1: stop at the end of this step
- `box.tokens` · 0x1001FC50 · u32 · tokens confirmed
- `box.version` · 0x1001FC04 · u32 · 프로그램이 설정한 버전이다.
- `box.waits` · 0x1001FC40 · u32 · records sent; times a record had to wait for places
- `box.windows` · 0x1001FC68 · u32 · wishes for a rewrite, superblocks done, pages written, planes done again, windows opened
- `box.wishes` · 0x1001FC58 · u32 · wishes for a rewrite, superblocks done, pages written, planes done again, windows opened
- `fault.step` · +0x00C · u32 · fault.step
- `fault.value` · +0x008 · u32 · fault.value
- `fault.what` · +0x000 · u32 · E_*
- `fault.where` · +0x004 · u32 · node, channel or program counter

**세부 수용 조건** 0/2 통과

- `SOC.L33` · **gap** · 2 ns 클록 기준으로 레코드 하나를 보내는 데 최대 150사이클을 쓴다.
- `SOC.L33~2` · **gap** · 컨트롤러 점유율은 50% 이하여야 한다.

**다음 조치 · 담당 제안 타일 제어** 두 CPU의 명령·응답을 확인했습니다. 2 ns 기준 레코드당 150사이클 이하와 CPU 점유율 50% 이하를 측정해야 합니다. · 2 ns 클록에서 레코드별 전송 최댓값 ≤150사이클, 같은 작업 구간의 컨트롤러 점유율 ≤50%를 함께 측정한다.

## IP-npu-R17

**[npu/R17](../../index.html#sdd/npu/R17) · Allow for clock skew between tiles**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R17](../trace/IP-npu-R17.md) → [V-npu-R17](../trace/V-npu-R17.md)

**Micro Architecture Planning** · [MA-STA](../microarchitecture/MA-STA.md#ip-npu-r17) (primary) · [MA-BRIDGE](../microarchitecture/MA-BRIDGE.md#ip-npu-r17) (shared)

**요구사항** 위상 이동 1152~1760 ps에서 데이터 오류가 없어야 하고, 허용 범위 밖에서 벤치가 오류를 검출해야 한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PHYSICAL` 다이 구현과 타이밍 → `SS-STA` 클록·리셋 검증 → `npu/R17`

설계별 클록·면적·배선 한계를 만족하고 타일 간 클록과 리셋 도메인 경계를 검증한다. 위상 편차와 도메인 교차 및 합성 타이밍을 각각 점검한다.

**Concept to GDS · shared** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-MESH` 메모리·다이 간 전송 → `SS-BRIDGE` 다이 간 브리지 → `npu/R17`

두 연산 다이의 메모리와 타일 사이에서 읽기·쓰기·합계를 동시에 전달하며 처리량과 지연 기준을 지킨다. 반대편 다이에 메모리 데이터와 활성값·합계를 전달한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/gray_port.sv L83](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/gray_port.sv#L83)
- implementation · [rtl/soc/ss_port.sv L123](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ss_port.sv#L123)

**세부 수용 조건** 0/3 통과

- `SOC.L34` · **gap** · 링크 위상 이동 1,152 ps에서 오류 없이 전달해야 한다.
- `SOC.L34~2` · **gap** · 허용 상한 1,760 ps까지 위상 이동 시험을 확장한다.
- `SOC.L34~3` · **gap** · 허용 상한을 넘는 조건에서 벤치가 실패를 검출해야 한다.

**다음 조치 · 담당 제안 클록·리셋 검증** 위상 예산 계산입니다. 경계 안에서 무오류, 경계 밖에서 시험이 오류를 잡는지 검증해야 합니다. · 위상 이동 1152~1760 ps에서 데이터 오류가 없어야 하고, 허용 범위 밖에서 벤치가 오류를 검출해야 한다.

## IP-npu-R18

**[npu/R18](../../index.html#sdd/npu/R18) · Meet the synthesis clock targets**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R18](../trace/IP-npu-R18.md) → [V-npu-R18](../trace/V-npu-R18.md)

**Micro Architecture Planning** · [MA-STA](../microarchitecture/MA-STA.md#ip-npu-r18) (primary)

**요구사항** 전 대상 블록의 배선 제외 TT 합성 결과가 각각 ≥1.15 GHz, 제어기는 ≥500 MHz여야 한다. 누락된 블록이 있으면 보류한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PHYSICAL` 다이 구현과 타이밍 → `SS-STA` 클록·리셋 검증 → `npu/R18`

설계별 클록·면적·배선 한계를 만족하고 타일 간 클록과 리셋 도메인 경계를 검증한다. 위상 편차와 도메인 교차 및 합성 타이밍을 각각 점검한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [flow/synth_sta.sh L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/flow/synth_sta.sh#L1)
- implementation · [rtl/attn/attn_tile.sv L20](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/attn/attn_tile.sv#L20)
- implementation · [rtl/soc/ctl_tile.sv L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ctl_tile.sv#L92)

**세부 수용 조건** 0/2 통과

- `SOC.L35` · **gap** · 하드 매크로 대상 블록은 배선 없는 합성 TT 조건에서 각각 1.15 GHz 이상이어야 한다.
- `SOC.L35~2` · **gap** · 컨트롤러는 별도 목표인 500 MHz를 충족해야 한다.

**다음 조치 · 담당 제안 클록·리셋 검증** 일부 블록의 합성 결과가 있다. 전체 하드 블록 목록의 동일 코너 결과는 확보되지 않았다. 보완 후 지정 조건을 재검증한다.

## IP-npu-R19

**[npu/R19](../../index.html#sdd/npu/R19) · Replay a step after losing a flash page**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R19](../trace/IP-npu-R19.md) → [V-npu-R19](../trace/V-npu-R19.md)

**Micro Architecture Planning** · [MA-FAULT](../microarchitecture/MA-FAULT.md#ip-npu-r19) (primary)

**요구사항** 페이지 유실을 주입해 스택·채널·레인·페이지가 모두 기록되고 스텝 재실행 후 최종 출력이 정상 실행과 비트 단위로 일치하는지 본다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-RECOVER` 전송 장애 처리 → `SS-FAULT` 패키지 장애 복구 → `npu/R19`

링크 또는 플래시 경로를 잃으면 영향 범위를 식별하고 부분 데이터를 숨긴 채 재실행하거나 실패를 보고한다. 스택·채널별 오류와 부분 복사를 검출하고 요청을 단 한 번 종료한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbf_rd_lane_ctl.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf_rd_lane_ctl.sv#L1)
- implementation · [sw/ctl/play.c L278](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L278)
- implementation · [sw/ctl/play.c L281](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L281)

- R13 · Read · 복구 후 전체 스텝 출력을 장애 없는 기준값과 비트 단위로 비교한다. (gap)

**FW** fault, read · `python3 tools/context.py npu/R19 --full`

- `LINK_EVENT` · 0x30104000 · RW/CLEAR · 레인별 카운터다. 마지막 페이지 정보를 읽은 뒤 쓰기로 두 카운터를 동시에 지운다.
- `LINK_LAST` · 0x30104004 · RO · 마지막 유실 페이지와 플래시 상태다. 카운터가 0이면 이전 값을 신뢰하지 않는다.
- `box.doubts` · 0x1001FDC0 · u32 · pages that did not come while their block was written again: no loss if the repeated step has them
- `box.lost` · 0x1001FC54 · u32 · pages that could not be read, all sources
- `box.lost_page` · 0x1001FD80 · u32 · {channel 27+5, page and lane 0+24} of the last 16 pages lost: the host writes their blocks again

**세부 수용 조건** 0/3 통과

- `SOC.L36` · **gap** · 플래시 페이지 유실 로그에 스택·채널·레인·페이지를 모두 기록한다.
- `SOC.L36~2` · **gap** · 페이지 유실 시 해당 스텝을 반복 실행한다.
- `SOC.L36~3` · **gap** · 재실행 후 최종 결과가 장애 없는 실행과 비트 단위로 같아야 한다.

**다음 조치 · 담당 제안 패키지 장애 복구** 페이지 오류 처리와 재실행 루프는 확인했다. 모든 로그 필드의 종단 연결은 미확인이다. 보완 후 지정 조건을 재검증한다.

## IP-npu-R2

**[npu/R2](../../index.html#sdd/npu/R2) · Move HBM weights around the ring**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R2](../trace/IP-npu-R2.md) → [V-npu-R2](../trace/V-npu-R2.md)

**Micro Architecture Planning** · [MA-WEIGHT](../microarchitecture/MA-WEIGHT.md#ip-npu-r2) (primary) · [MA-MEM](../microarchitecture/MA-MEM.md#ip-npu-r2) (shared)

**요구사항** 모든 링 동시 부하에서 21단 단순 메모리의 상·하향 ≥193.3·192 GB/s, 컨트롤러 연결 시 양방향 각각 ≥110 GB/s와 쓰기 뒤 읽기 일치를 확인한다.

**Concept to GDS · primary** `ARD-COMPUTE` 공통 추론 아키텍처 → `SOC-FEED` 가중치 공급 → `SS-WEIGHT` 가중치 이동 → `npu/R2`

전문가 엔진에 가중치를 공급하고 HBM 링 전송률과 모델별 플래시 활용률을 각각 평가한다. 네트워크를 포함한 전문가 엔진과 링의 유효 공급률을 유지한다.

**Concept to GDS · shared** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-MESH` 메모리·다이 간 전송 → `SS-MEM` 메모리 네트워크 → `npu/R2`

두 연산 다이의 메모리와 타일 사이에서 읽기·쓰기·합계를 동시에 전달하며 처리량과 지연 기준을 지킨다. HBM 포트와 네트워크의 양방향 부하에서 처리량과 지연 한계를 지킨다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/hbm/hbm_ctrl.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbm/hbm_ctrl.sv#L1)
- implementation · [rtl/soc/mem_end.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L97)
- implementation · [rtl/soc/ring_link.sv L53](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ring_link.sv#L53)

- `PKT_WINDOW` · 0x200000D0 · RW · CPU가 접근할 2 GiB HBM 창을 고른다. 창 변경 시 WIN_SYNC 순서를 지킨다.
- `WIN_AHEAD` · 0x200000D4 · RW · 선행 읽기 설정. 초기화 시 FW는 4를 쓴다.

**세부 수용 조건** 0/4 통과

- `SOC.L22` · **gap** · 단순 메모리에서 각 방향 21단을 두고 모든 링 링크가 동시에 상향 193.3 GB/s에 도달해야 한다.
- `SOC.L22~2` · **gap** · 같은 조건에서 각 링크는 하향 192 GB/s에 도달해야 한다.
- `SOC.L22~3` · **gap** · HBM 컨트롤러를 연결하면 상향과 하향 모두 동시에 110 GB/s 이상이어야 한다.
- `SOC.L22~4` · **gap** · 쓰기 이후 요청한 읽기는 그 쓰기 데이터를 반환해야 한다.

**다음 조치 · 담당 제안 가중치 이동** 단독 컨트롤러 수치로는 모든 링의 동시 양방향 대역폭과 쓰기 후 읽기를 판정할 수 없습니다. · 모든 링 동시 부하에서 21단 단순 메모리의 상·하향 ≥193.3·192 GB/s, 컨트롤러 연결 시 양방향 각각 ≥110 GB/s와 쓰기 뒤 읽기 일치를 확인한다.

## IP-npu-R20

**[npu/R20](../../index.html#sdd/npu/R20) · Stay inside the die area and routing budgets**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R20](../trace/IP-npu-R20.md) → [V-npu-R20](../trace/V-npu-R20.md)

**Micro Architecture Planning** · [MA-AREA](../microarchitecture/MA-AREA.md#ip-npu-r20) (primary)

**요구사항** 33 × 26 mm의 각 다이에서 추가 셀과 RAM ≤60 mm², 모든 채널과 타일 상부의 경로별 트랙 사용률 ≤60%를 최종 도면과 대조한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PHYSICAL` 다이 구현과 타이밍 → `SS-AREA` 물리 설계 → `npu/R20`

설계별 클록·면적·배선 한계를 만족하고 타일 간 클록과 리셋 도메인 경계를 검증한다. 다이 외곽과 신규 면적·배선 사용량을 제한한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [docs/design/soc.md L296](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/soc.md#L296)
- implementation · [studies/soc_arch/geo5.py L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/studies/soc_arch/geo5.py#L1)

**세부 수용 조건** 0/4 통과

- `SOC.L37` · **gap** · 다이별 추가 표준셀과 RAM의 면적 합이 60 mm2 이하여야 한다.
- `SOC.L37~2` · **gap** · 모든 배선 채널에서 트랙 사용률이 60% 이하여야 한다.
- `SOC.L37~3` · **gap** · 타일 위 트랙 사용률도 60% 이하여야 한다.
- `SOC.L37~4` · **gap** · 다이 외곽 치수는 33 × 26 mm다.

**다음 조치 · 담당 제안 물리 설계** 다이 형상 계산은 있으나 완성 다이의 배치·배선 자료는 없다. 보완 후 지정 조건을 재검증한다.

## IP-npu-R21

**[npu/R21](../../index.html#sdd/npu/R21) · Run flash maintenance in the background**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R21](../trace/IP-npu-R21.md) → [V-npu-R21](../trace/V-npu-R21.md)

**Micro Architecture Planning** · [MA-HOST](../microarchitecture/MA-HOST.md#ip-npu-r21) (primary) · [MA-WEAR](../microarchitecture/MA-WEAR.md#ip-npu-r21) (shared)

**요구사항** M4·V4.1의 스택당 재기록률이 최고 속도에서 각각 ≥5.7·4.6 GB/s, 열 제한에서 ≥1.2·1.0 GB/s이며 R1 성능 하락이 1% 이하여야 한다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-EXEC` 호스트·CPU·스케줄링 → `SS-HOST` 호스트·DMA → `npu/R21`

컨트롤러가 호스트 요청을 받아 레코드를 제때 발행하고 결과와 백그라운드 복사를 관리한다. 호스트 요청과 로짓의 수명을 지키고 플래시 관리 전송을 수행한다.

**Concept to GDS · shared** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-WEAR` 마모·리프레시 → `npu/R21`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 블록별 이력을 보고하고 마모 분산과 재기록 정책을 적용한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/chan_dma.sv L192](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/chan_dma.sv#L192)
- implementation · [sw/ctl/care.c L232](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/care.c#L232)
- implementation · [sw/ctl/care.c L247](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/care.c#L247)

**FW** care, dma · `python3 tools/context.py npu/R21 --full`

- `DMA_BUSY` · 0x30000028 · RO · 채널별 전송 진행 마스크다. 0만 보고 완료 큐 처리를 생략하지 않는다.
- `DMA_GO` · 0x30000020 · RW/CMD · 읽으면 발행 가능한 채널 마스크가 나온다. 쓸 때 1인 채널에 공통 명령을 발행한다. 수락하지 못한 비트를 확인한다.
- `DMA_HI` · 0x30000064 · RW · 허용할 HBM 워드 구간의 상한이다. 리셋 시 LO와 HI가 모두 0이라 복사할 수 없다.
- `DMA_ID` · 0x30000000 · RO · DMA 인터페이스 버전을 확인한다.
- `DMA_IRQ` · 0x30000008 · RW · STATE의 인터럽트 마스크. FW는 3을 써서 완료와 오류를 허용한다.
- `DMA_LO` · 0x30000060 · RW · 허용할 HBM 워드 구간의 하한이다. 시작 전 HI도 설정한다.
- `DMA_PAGE` · 0x30000014 · RW · 쓰기 비트 1은 HBM에서 플래시로, 0은 반대 방향이다. 페이지와 레인을 함께 지정한다.
- `DMA_REFUSED` · 0x30000024 · W1C · 거절된 채널의 비트를 저장한 뒤 해당 비트만 1로 지운다.
- `DMA_SHARE` · 0x30000010 · RW · 스트림 옆에서 복사에 배분하는 설정이다. 과열 시 FW가 0으로 쓴다.
- `DMA_SIZE` · 0x30000004 · RO · 채널 수와 채널별 미회수 명령 한도. 기본값은 32채널과 4건이다.
- `DMA_STATE` · 0x3000000C · RO/W1C · 0~2는 현재 상태다. 창 종료 표시는 해당 비트에 1을 써서 지운다. 창 수는 NC에 따라 달라진다.
- `DMA_TAG` · 0x3000001C · RW · 하위 16비트에 페이지 수를 쓴다. FW는 LOAD에 태그 0x80을 사용한다.
- `DMA_WINDOW` · 0x30000040 · RW · 16채널 단위로 연 창의 잔여 사이클이다. 0을 쓰면 해당 창이 닫힌다.
- `DMA_WORD` · 0x30000018 · RW · HBM 포트 기준 256 B 워드 인덱스다. CPU 바이트 주소와 구분한다.

**세부 수용 조건** 0/5 통과

- `SOC.L38` · **gap** · 최대 속도에서 M4의 마모 블록 재기록 대역폭을 스택당 5.7 GB/s로 확보한다.
- `SOC.L38~2` · **gap** · 최대 속도에서 V4.1-Flash 재기록 대역폭을 스택당 4.6 GB/s로 확보한다.
- `SOC.L38~3` · **gap** · 열 제한 장시간 동작에서 M4 재기록 대역폭을 스택당 1.2 GB/s로 확보한다.
- `SOC.L38~4` · **gap** · 열 제한 장시간 동작에서 V4.1-Flash 재기록 대역폭을 스택당 1.0 GB/s로 확보한다.
- `SOC.L38~5` · **gap** · 재기록 중 R1의 대역폭을 목표 대비 1% 이내로 유지한다.

**다음 조치 · 담당 제안 호스트·DMA** 모델·열 조건별 재기록 대역폭과 R1 대비 성능 저하 1% 이내를 동시에 측정해야 합니다. · M4·V4.1의 스택당 재기록률이 최고 속도에서 각각 ≥5.7·4.6 GB/s, 열 제한에서 ≥1.2·1.0 GB/s이며 R1 성능 하락이 1% 이하여야 한다.

## IP-npu-R22

**[npu/R22](../../index.html#sdd/npu/R22) · Keep model outputs on the chip**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R22](../trace/IP-npu-R22.md) → [V-npu-R22](../trace/V-npu-R22.md)

**Micro Architecture Planning** · [MA-HOST](../microarchitecture/MA-HOST.md#ip-npu-r22) (primary) · [MA-CONFIG](../microarchitecture/MA-CONFIG.md#ip-npu-r22) (shared)

**요구사항** 호스트 명령은 정확히 64 B이고 정상·오류·재시도에서 로짓 데이터가 칩 외부 인터페이스에 나타나지 않아야 한다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-EXEC` 호스트·CPU·스케줄링 → `SS-HOST` 호스트·DMA → `npu/R22`

컨트롤러가 호스트 요청을 받아 레코드를 제때 발행하고 결과와 백그라운드 복사를 관리한다. 호스트 요청과 로짓의 수명을 지키고 플래시 관리 전송을 수행한다.

**Concept to GDS · shared** `ARD-COMPUTE` 공통 추론 아키텍처 → `SOC-MODEL` 여러 모델의 실행 → `SS-CONFIG` 실행 테이블 → `npu/R22`

공통 RTL과 펌웨어에서 모델별 형상, 요청 길이, 전문가·어텐션·인덱스 연산을 설정으로 선택한다. 같은 실행 환경에서 모델과 요청 길이를 테이블로 선택한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [docs/design/soc.md L269](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/design/soc.md#L269)
- implementation · [sw/ctl/box.h L25](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/box.h#L25)
- implementation · [sw/ctl/main.c L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/main.c#L1)

**FW** mail · `python3 tools/context.py npu/R22 --full`

**세부 수용 조건** 0/2 통과

- `SOC.L38~6` · **gap** · 호스트 명령의 길이는 64 B다.
- `SOC.L38~7` · **gap** · 로짓을 칩 밖으로 내보내지 않는다.

**다음 조치 · 담당 제안 호스트·DMA** 테스트용 메일박스와 명령 설계는 있다. 실제 호스트 링크 및 로짓 차단에 대한 종단 확인이 남았다. 보완 후 지정 조건을 재검증한다.

## IP-npu-R23

**[npu/R23](../../index.html#sdd/npu/R23) · Return the same result regardless of timing**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R23](../trace/IP-npu-R23.md) → [V-npu-R23](../trace/V-npu-R23.md)

**Micro Architecture Planning** · [MA-COHERENCE](../microarchitecture/MA-COHERENCE.md#ip-npu-r23) (primary)

**요구사항** 쓰기 ADD 후 시작한 읽기는 최신값을 반환해야 한다. 지연·위상·정지를 각각 독립 변경해 결과가 비트 단위로 같아야 한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-ORDER` 읽기·쓰기 일관성 → `SS-COHERENCE` 메모리 일관성 → `npu/R23`

선행 쓰기가 끝난 뒤의 읽기는 새 값을 보고, 늦은 응답이 다른 요청에 귀속되지 않아야 한다. 쓰기 전후의 읽기 가시성과 스텝 재실행 결정성을 보장한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/mem_end.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L97)
- implementation · [rtl/soc/mem_node.sv L149](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_node.sv#L149)
- implementation · [sw/ctl/play.c L278](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L278)

**FW** play · `python3 tools/context.py npu/R23 --full`

- `WIN_SYNC` · 0x200000D8 · CMD · 명령 시작 전 FW가 3을 써서 진행 중인 전송을 기다리고 기존 데이터를 무효화한다.

**세부 수용 조건** 0/4 통과

- `SOC.L39` · **gap** · 쓰기의 ADD 이후 요청한 읽기는 그 쓰기의 결과를 봐야 한다.
- `SOC.L39~2` · **gap** · 통신 지연을 바꿔도 결과 비트가 같아야 한다.
- `SOC.L39~3` · **gap** · 클록 위상을 바꿔도 결과 비트가 같아야 한다.
- `SOC.L39~4` · **gap** · 정지 패턴을 바꿔도 결과 비트가 같아야 한다.

**다음 조치 · 담당 제안 메모리 일관성** 메모리 중재와 레코드 순서 제어는 있다. 모든 경로의 ADD 가시성과 스텝 경계 처리는 미확인이다. 보완 후 지정 조건을 재검증한다.

## IP-npu-R3

**[npu/R3](../../index.html#sdd/npu/R3) · Run both models on the same hardware and firmware**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-FW](../trace/SS-FW.md) → [IP-npu-R3](../trace/IP-npu-R3.md) → [V-npu-R3](../trace/V-npu-R3.md)

**Micro Architecture Planning** · [MA-CONFIG](../microarchitecture/MA-CONFIG.md#ip-npu-r3) (primary) · [MA-EXPERT](../microarchitecture/MA-EXPERT.md#ip-npu-r3) (shared)

**요구사항** R4~R6의 모든 모델 형상을 동일 RTL 파라미터 및 동일 펌웨어 해시로 실행하고 모델별 정답과 대조한다.

**Concept to GDS · primary** `ARD-COMPUTE` 공통 추론 아키텍처 → `SOC-MODEL` 여러 모델의 실행 → `SS-CONFIG` 실행 테이블 → `npu/R3`

공통 RTL과 펌웨어에서 모델별 형상, 요청 길이, 전문가·어텐션·인덱스 연산을 설정으로 선택한다. 같은 실행 환경에서 모델과 요청 길이를 테이블로 선택한다.

**Concept to GDS · shared** `ARD-COMPUTE` 공통 추론 아키텍처 → `SOC-MODEL` 여러 모델의 실행 → `SS-TILES` 연산 타일 → `npu/R3`

공통 RTL과 펌웨어에서 모델별 형상, 요청 길이, 전문가·어텐션·인덱스 연산을 설정으로 선택한다. 설계 범위 안의 전문가·키·값·헤드·인덱스를 처리한다.

**구현** partial · **검증** blocked · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/ctl_tile.sv L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ctl_tile.sv#L92)
- implementation · [sw/ctl/play.c L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L66)
- implementation · [tools/soc/mktable.py L339](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tools/soc/mktable.py#L339)

**FW** boot, play · `python3 tools/context.py npu/R3 --full`

- `table.care` · +0x02C · u32 · first word of the buffers of the flash care in every port, CARE_WORDS long, inside WINDOW's 2 GiB
- `table.end` · +0x008 · u32 · {adds per step 16+16, counter 0+6}: when the counter of this node has grown by this, the step is over
- `table.entries` · +0x004 · u32 · table.entries
- `table.errors` · +0x030 · u32 · counter to which the nodes add when they meet an error (soc.md, +0x10C); 0: none
- `table.holders` · +0x044 · u32 · nodes that keep the request table of half 0, 1: {rows 10+17, columns 0+10}
- `table.lead` · +0x014 · u32 · cycles from the first record of a step to its first read of the flash, at least
- `table.magic` · +0x000 · u32 · table.magic
- `table.may_wait` · +0x054 · u32 · only when more superblocks than these wait
- `table.n_numbers` · +0x04C · u32 · words at `numbers`, at most 2,048
- `table.numbers` · +0x038 · u32 · address in the window: token numbers of the next step, 32 bits each, place T
- `table.pause` · +0x050 · u32 · cycles of the strips that the start of a step may wait while the flash is written; 0: never
- `table.quiet` · +0x00C · u32 · the same for "the flash has nothing left to read": the window opens; 0: never
- `table.requests` · +0x03C · u32 · address in the window: request tables of both halves at the start, 2 x 64 x 16 bytes
- `table.rest` · +0x058 · u32 · table.rest
- `table.setup` · +0x018 · u32 · raw packets before the first step: index of the first in units of 128 bytes, number
- `table.setup_n` · +0x01C · u32 · raw packets before the first step: index of the first in units of 128 bytes, number
- `table.shape` · +0x040 · u32 · how a place T is made, and how many requests there are; 0: the chip, SHAPE_CHIP
- `table.share` · +0x028 · u32 · DMA: part of the read places beside the stream
- `table.skip` · +0x020 · u32 · raw packets that bring all counters forward by one step; needed if `flip` is patched, see play.c
- `table.skip_n` · +0x024 · u32 · raw packets that bring all counters forward by one step; needed if `flip` is patched, see play.c
- `table.tokens` · +0x034 · u32 · {tokens per request 16+5, words of events of type 2 per step 0+12}; 0: the program does not follow lengths
- `table.window` · +0x010 · u32 · cycles of the strips from there until the next step reads the flash, at least; the window stays open so long

**세부 수용 조건** 0/2 통과

- `SOC.L23` · **blocked** · R4~R6 범위의 모델 파일 전부에 동일한 RTL 파라미터를 사용한다.
- `SOC.L23~2` · **blocked** · 대상 모델 전체가 바이트 단위로 동일한 펌웨어 이미지에서 실행되어야 한다.

**다음 조치 · 담당 제안 실행 테이블** M4·V4.1 실행 테이블에 engine 설정 누락 · 두 축소 모델만 확인 해소 후 관련 조건을 다시 판정한다.

## IP-npu-R4

**[npu/R4](../../index.html#sdd/npu/R4) · Support the required expert shapes**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-EXEC](../trace/SS-EXEC.md) → [IP-npu-R4](../trace/IP-npu-R4.md) → [V-npu-R4](../trace/V-npu-R4.md)

**Micro Architecture Planning** · [MA-EXPERT](../microarchitecture/MA-EXPERT.md#ip-npu-r4) (primary)

**요구사항** 입력 8192에서 4비트 2048토큰·8비트 1024토큰, 선택 32, 전문가 2048 및 2종 형상을 시험한다. 75.5 Mbit 초과는 거부한다.

**Concept to GDS · primary** `ARD-COMPUTE` 공통 추론 아키텍처 → `SOC-MODEL` 여러 모델의 실행 → `SS-TILES` 연산 타일 → `npu/R4`

공통 RTL과 펌웨어에서 모델별 형상, 요청 길이, 전문가·어텐션·인덱스 연산을 설정으로 선택한다. 설계 범위 안의 전문가·키·값·헤드·인덱스를 처리한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/engine/expert_engine.sv L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/engine/expert_engine.sv#L129)
- implementation · [rtl/soc/eng_adapter.sv L126](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter.sv#L126)
- implementation · [tools/soc/check_table.py L116](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tools/soc/check_table.py#L116)

**세부 수용 조건** 0/7 통과

- `SOC.L24` · **gap** · 입력 8,192개, 4비트 활성값에서 레이어당 토큰 2,048개를 지원한다.
- `SOC.L24~2` · **gap** · 입력 8,192개, 8비트 활성값에서 레이어당 토큰 1,024개를 지원한다.
- `SOC.L24~3` · **gap** · 검사기가 활성값 저장 한계 75.5 Mbit를 초과한 구성을 거부해야 한다.
- `SOC.L24~4` · **gap** · 선택 수 32를 지원한다.
- `SOC.L24~5` · **gap** · 레이어당 최대 2,048개, 스택당 512개의 전문가를 지원한다.
- `SOC.L24~6` · **gap** · 동일 모델에 두 종류의 전문가 형식을 허용한다.
- `SOC.L24~7` · **gap** · 동일 모델에서 레이어별 한계값을 다르게 설정할 수 있어야 한다.

**다음 조치 · 담당 제안 연산 타일** 활성값 저장소와 선택 경로가 있다. 8비트 최대 형상 및 복수 전문가 형식의 전체 범위는 미확인이다. 보완 후 지정 조건을 재검증한다.

## IP-npu-R5

**[npu/R5](../../index.html#sdd/npu/R5) · Handle different attention shapes**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-EXEC](../trace/SS-EXEC.md) → [IP-npu-R5](../trace/IP-npu-R5.md) → [V-npu-R5](../trace/V-npu-R5.md)

**Micro Architecture Planning** · [MA-ATTN](../microarchitecture/MA-ATTN.md#ip-npu-r5) (primary)

**요구사항** 키 64~1088, 값 64~1024, 헤드 1~16, 단위 1~128의 경계와 접근 유형별로 참조 attention에 일치해야 한다. 두 소스 및 플래시 적재도 포함한다.

**Concept to GDS · primary** `ARD-COMPUTE` 공통 추론 아키텍처 → `SOC-MODEL` 여러 모델의 실행 → `SS-TILES` 연산 타일 → `npu/R5`

공통 RTL과 펌웨어에서 모델별 형상, 요청 길이, 전문가·어텐션·인덱스 연산을 설정으로 선택한다. 설계 범위 안의 전문가·키·값·헤드·인덱스를 처리한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/attn/attn_kvbuf.sv L59](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/attn/attn_kvbuf.sv#L59)
- implementation · [rtl/attn/attn_tile.sv L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/attn/attn_tile.sv#L129)

**세부 수용 조건** 0/7 통과

- `SOC.L25` · **gap** · 키 길이 64~1,088을 지원한다.
- `SOC.L25~2` · **gap** · 값 길이 64~1,024를 지원한다.
- `SOC.L25~3` · **gap** · 키·값 헤드 수 1~16을 지원한다.
- `SOC.L25~4` · **gap** · 전체 항목, 최근 항목, 선택 항목 접근을 각각 제공한다.
- `SOC.L25~5` · **gap** · 접근 단위 1~128을 지원한다.
- `SOC.L25~6` · **gap** · 플래시에 남은 단위가 필요하면 어텐션 시작 전에 HBM에 준비해야 한다.
- `SOC.L25~7` · **gap** · 두 소스를 하나의 softmax에 반영해야 한다.

**다음 조치 · 담당 제안 연산 타일** 타일과 KV 버퍼가 있다. 플래시 사전 적재와 두 소스 통합 softmax의 전체 경로는 미확인이다. 보완 후 지정 조건을 재검증한다.

## IP-npu-R6

**[npu/R6](../../index.html#sdd/npu/R6) · Select the right blocks in a single scan**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-EXEC](../trace/SS-EXEC.md) → [IP-npu-R6](../trace/IP-npu-R6.md) → [V-npu-R6](../trace/V-npu-R6.md)

**Micro Architecture Planning** · [MA-VECTOR](../microarchitecture/MA-VECTOR.md#ip-npu-r6) (primary)

**요구사항** 4~64헤드, 128·256차원, 키 간격 1·2·4·8·16, 선택 16~2048, 합·최대 방식에서 한 번의 스캔으로 토큰당 1~4개 목록을 정답과 대조한다.

**Concept to GDS · primary** `ARD-COMPUTE` 공통 추론 아키텍처 → `SOC-MODEL` 여러 모델의 실행 → `SS-TILES` 연산 타일 → `npu/R6`

공통 RTL과 펌웨어에서 모델별 형상, 요청 길이, 전문가·어텐션·인덱스 연산을 설정으로 선택한다. 설계 범위 안의 전문가·키·값·헤드·인덱스를 처리한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/vec/block_topk.sv L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/vec/block_topk.sv#L76)
- implementation · [rtl/vec/vec_score16.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/vec/vec_score16.sv#L21)

**세부 수용 조건** 0/6 통과

- `SOC.L26` · **gap** · 인덱스 헤드 수 4~64를 지원한다.
- `SOC.L26~2` · **gap** · 인덱스 벡터 길이 128과 256을 지원한다.
- `SOC.L26~3` · **gap** · 키의 간격을 토큰 1·2·4·8·16개 중 하나로 정할 수 있다.
- `SOC.L26~4` · **gap** · 선택 단위 수 16~2,048을 지원한다.
- `SOC.L26~5` · **gap** · 헤드별 결과를 합과 최댓값 두 방식으로 집계한다.
- `SOC.L26~6` · **gap** · 키를 한 번 순회해 토큰당 목록 1~4개를 생성한다.

**다음 조치 · 담당 제안 연산 타일** 점수 계산과 상위 선택은 있으나 데모의 일부 목록은 미리 주어진다. 보완 후 지정 조건을 재검증한다.

## IP-npu-R7

**[npu/R7](../../index.html#sdd/npu/R7) · Run short and long requests together**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-EXEC](../trace/SS-EXEC.md) → [IP-npu-R7](../trace/IP-npu-R7.md) → [V-npu-R7](../trace/V-npu-R7.md)

**Micro Architecture Planning** · [MA-CONFIG](../microarchitecture/MA-CONFIG.md#ip-npu-r7) (primary)

**요구사항** 반 다이별 64항목 표를 고정한 채 8K·114K를 절반씩 처리한다. 정렬 시 평균과의 허용차 및 비정렬 시 19% 추가 비용의 판정 기준을 확정하고 측정한다.

**Concept to GDS · primary** `ARD-COMPUTE` 공통 추론 아키텍처 → `SOC-MODEL` 여러 모델의 실행 → `SS-CONFIG` 실행 테이블 → `npu/R7`

공통 RTL과 펌웨어에서 모델별 형상, 요청 길이, 전문가·어텐션·인덱스 연산을 설정으로 선택한다. 같은 실행 환경에서 모델과 요청 길이를 테이블로 선택한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [studies/soc_arch/mixed.py L9](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/studies/soc_arch/mixed.py#L9)
- implementation · [tools/soc/mktable.py L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tools/soc/mktable.py#L1)

**세부 수용 조건** 0/4 통과

- `SOC.L27` · **gap** · 반 다이당 64항목의 길이 표에서 요청별 길이를 유지한다.
- `SOC.L27~2` · **gap** · 요청 길이가 섞여도 스텝의 작업 표를 바꿀 필요가 없어야 한다.
- `SOC.L27~3` · **gap** · 8K·114K 요청을 절반씩 유사 길이 순서로 배치할 때 두 처리 시간의 평균과 비교한다. 허용 오차는 합의가 필요하다.
- `SOC.L27~4` · **gap** · 정렬하지 않은 혼합 배치의 평균 추가 비용 19%는 계산 기준으로 재현한다. 합격 상한인지 별도 확인한다.

**다음 조치 · 담당 제안 실행 테이블** 혼합 부하 계산과 테이블 생성기는 있다. 64항목 길이 표의 전체 RTL 동작과 허용 오차는 미확정이다. 보완 후 지정 조건을 재검증한다.

## IP-npu-R8

**[npu/R8](../../index.html#sdd/npu/R8) · Keep the flash busy across context lengths**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-EXEC](../trace/SS-EXEC.md) → [IP-npu-R8](../trace/IP-npu-R8.md) → [V-npu-R8](../trace/V-npu-R8.md)

**Micro Architecture Planning** · [MA-MODEL-PERF](../microarchitecture/MA-MODEL-PERF.md#ip-npu-r8) (primary)

**요구사항** 체인 모델의 M4 이용률은 8K·32K·114K에서 각각 ≥0.92, 294K에서 ≥0.89다. V4.1-Flash는 8K ≥0.73, 114K ≥0.69다.

**Concept to GDS · primary** `ARD-COMPUTE` 공통 추론 아키텍처 → `SOC-FEED` 가중치 공급 → `SS-MODEL-PERF` 성능 모델 → `npu/R8`

전문가 엔진에 가중치를 공급하고 HBM 링 전송률과 모델별 플래시 활용률을 각각 평가한다. 모델과 문맥 길이에 따른 활용률을 체인 시뮬레이터의 측정점별로 판정한다.

**구현** model · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 6건

- implementation · [results/engine_speed.json L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/results/engine_speed.json#L1)
- implementation · [studies/soc_arch/play.py L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/studies/soc_arch/play.py#L21)
- implementation · [studies/soc_arch/runs_final.py L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/studies/soc_arch/runs_final.py#L30)
- evidence · [ontology/mapping/mapwork/ac/runs/chain.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/chain.json)

**세부 수용 조건** 4/4 통과

- `SOC.L28` · **pass** · RTL 벤치 속도를 입력한 체인 모델에서 M4의 114K 이하 플래시 활용률이 0.92 이상이어야 한다.
- `SOC.L28~2` · **pass** · 같은 기준에서 M4 294K의 활용률은 0.89 이상이어야 한다.
- `SOC.L28~3` · **pass** · 같은 기준에서 V4.1-Flash 8K의 활용률은 0.73 이상이어야 한다.
- `SOC.L28~4` · **pass** · 같은 기준에서 V4.1-Flash 114K의 활용률은 0.69 이상이어야 한다.

**다음 조치 · 담당 제안 성능 모델** 모델의 입력과 적용 범위를 검토한다. 하드웨어 승인에는 별도 시험이 필요하다.

## IP-npu-R9

**[npu/R9](../../index.html#sdd/npu/R9) · Share memory bandwidth across tiles**

[ARD-04](../trace/ARD-04.md) → [SOC-04](../trace/SOC-04.md) → [SS-NOC](../trace/SS-NOC.md) → [IP-npu-R9](../trace/IP-npu-R9.md) → [V-npu-R9](../trace/V-npu-R9.md)

**Micro Architecture Planning** · [MA-MEM](../microarchitecture/MA-MEM.md#ip-npu-r9) (primary)

**요구사항** 반 다이 32타일에서 링 부하 없이 동시 64 B/사이클 및 이용률 ≥95%를 확인한다. 링 최대·k_share 0에서 ≥40 GB/s, 목록 8개·32블록 선행 시 이용률 ≥93%다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-MESH` 메모리·다이 간 전송 → `SS-MEM` 메모리 네트워크 → `npu/R9`

두 연산 다이의 메모리와 타일 사이에서 읽기·쓰기·합계를 동시에 전달하며 처리량과 지연 기준을 지킨다. HBM 포트와 네트워크의 양방향 부하에서 처리량과 지연 한계를 지킨다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

- implementation · [rtl/soc/mem_node.sv L149](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_node.sv#L149)
- implementation · [rtl/soc/mem_port.sv L107](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_port.sv#L107)
- implementation · [rtl/soc/mesh_router.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mesh_router.sv#L160)

**세부 수용 조건** 0/4 통과

- `SOC.L29` · **gap** · 링 트래픽이 없을 때 반 다이 32개 타일이 동시에 사이클당 64 B씩 받아야 한다.
- `SOC.L29~2` · **gap** · 링 트래픽이 없을 때 타일 가동률이 95% 이상이어야 한다.
- `SOC.L29~3` · **gap** · 링이 최대 속도이고 k_share가 0일 때도 포트가 40 GB/s 이상을 제공해야 한다.
- `SOC.L29~4` · **gap** · 설계서의 가중치 목록 8개와 32블록 선행 조건에서 타일 가동률이 93% 이상이어야 한다.

**다음 조치 · 담당 제안 메모리 네트워크** 포트 모델과 전체 RTL은 검증 범위가 다릅니다. 32개 타일과 링 부하별 처리량을 확인해야 합니다. · 반 다이 32타일에서 링 부하 없이 동시 64 B/사이클 및 이용률 ≥95%를 확인한다. 링 최대·k_share 0에서 ≥40 GB/s, 목록 8개·32블록 선행 시 이용률 ≥93%다.
