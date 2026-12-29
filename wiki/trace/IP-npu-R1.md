# Feed the expert engines at full speed

**Micro Architecture Planning** · [MA-WEIGHT · Expert weight delivery](../microarchitecture/MA-WEIGHT.md)

`IP-npu-R1` · [Guide](../guide.md) · [Design status](../../index.html)

With four channels and 32 rows, compare bandwidth before and after the mesh. Each channel should reach 191.5 GB/s for M4 and 191.3 GB/s for V4.1-Flash.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R1)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → IP-npu-R1 → [V-npu-R1](V-npu-R1.md)

Physical design · [npu_disp](PNR-npu_disp.md) · [pe_group_fp4](PNR-pe_group_fp4.md) · [system](PNR-system.md)

## Source and acceptance

[soc.md L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L21)

Review the [subsystem test](SS-EXEC.md) and [Needs evidence](V-npu-R1.md) for this requirement.

## 설계 기록 · 전문가 가중치 공급 대역폭

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → `npu/R1` → [검증 gap](V-npu-R1.md)

## 판정할 조건

메시 연결 전후를 동일 형상으로 짝지어 4채널·32행에서 M4 ≥191.5, V4.1-Flash ≥191.3 GB/s/채널을 확인한다. M4의 96개 전문가 기준을 먼저 일치시킨다.

## 출처

docs/design/soc.md:21

## 관련 설계 노트

- [SG3 목표와 NAND 병렬성 계산](../bandwidth.md) · HBF p. 16

## 구현 기준선

`full` · 활성값·선택 패킷을 받는 어댑터와 전문가 디스패치 경로가 있다. 저장된 M4 행은 전문가 24개, V4.1은 96개이며 둘 다 대체 블록을 썼다.

- [rtl/engine/expert_engine.sv L146](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/engine/expert_engine.sv#L146)
- [rtl/soc/eng_adapter.sv L121](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/eng_adapter.sv#L121)

## 추적

[시험·증거·보류 사유](V-npu-R1.md) → [npu_disp · accepted](PNR-npu_disp.md) / [pe_group_fp4 · accepted](PNR-pe_group_fp4.md) / [system · 별도 판정](PNR-system.md)
