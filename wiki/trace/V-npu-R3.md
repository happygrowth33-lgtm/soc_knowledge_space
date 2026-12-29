# Run both models on the same hardware and firmware

**Micro Architecture Planning** · [MA-CONFIG · Job table dispatch](../microarchitecture/MA-CONFIG.md) · [MA-EXPERT · Expert compute tile](../microarchitecture/MA-EXPERT.md)

`V-npu-R3` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Use one RTL configuration and firmware build. Compare each model’s output with its reference.

**Original review note** · The M4 and V4.1 run tables lack engine settings. Only two smaller models have run.

**Baseline · Blocked** · [Open in the dashboard](../../index.html#req/npu/R3)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [IP-npu-R3](IP-npu-R3.md) → V-npu-R3

## Source and evidence

[soc.md L23](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L23)

Integration test · [NPU firmware](SS-FW.md)

### Physical targets

[software](PNR-software.md) · Separate scope

## 설계 기록 · 한 회로와 펌웨어로 여러 모델 실행

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [npu/R3](IP-npu-R3.md) → V-npu-R3

**검증 기준선 · blocked**

M4·V4.1 실행 테이블에 engine 설정 누락 · 두 축소 모델만 확인

R4~R6의 모든 모델 형상을 동일 RTL 파라미터 및 동일 펌웨어 해시로 실행하고 모델별 정답과 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[software · 별도 판정](PNR-software.md)
