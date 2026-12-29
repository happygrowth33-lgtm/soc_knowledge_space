# Feed the expert engines at full speed

**Micro Architecture Planning** · [MA-WEIGHT · Expert weight delivery](../microarchitecture/MA-WEIGHT.md)

`V-npu-R1` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

With four channels and 32 rows, compare bandwidth before and after the mesh. Each channel should reach 191.5 GB/s for M4 and 191.3 GB/s for V4.1-Flash.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R1)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → [IP-npu-R1](IP-npu-R1.md) → V-npu-R1

## Source and evidence

[soc.md L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L21)

Integration test · [Expert and attention engines](SS-EXEC.md)

### Physical targets

[npu_disp](PNR-npu_disp.md) · Block accepted<br>[pe_group_fp4](PNR-pe_group_fp4.md) · Block accepted<br>[system](PNR-system.md) · Separate scope

## 설계 기록 · 전문가 가중치 공급 대역폭

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → [npu/R1](IP-npu-R1.md) → V-npu-R1

**검증 기준선 · gap**

저장된 대역폭은 메시 추가 전의 기준입니다. 같은 형상에서 메시 유무를 짝지어 비교해야 합니다.

메시 연결 전후를 동일 형상으로 짝지어 4채널·32행에서 M4 ≥191.5, V4.1-Flash ≥191.3 GB/s/채널을 확인한다. M4의 96개 전문가 기준을 먼저 일치시킨다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[npu_disp · accepted](PNR-npu_disp.md) / [pe_group_fp4 · accepted](PNR-pe_group_fp4.md) / [system · 별도 판정](PNR-system.md)
