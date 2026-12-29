# Run both models on the same hardware and firmware

**Micro Architecture Planning** · [MA-CONFIG · Job table dispatch](../microarchitecture/MA-CONFIG.md) · [MA-EXPERT · Expert compute tile](../microarchitecture/MA-EXPERT.md)

`IP-npu-R3` · [Guide](../guide.md) · [Design status](../../index.html)

Use one RTL configuration and firmware build. Compare each model’s output with its reference.

**Original review note** · The M4 and V4.1 run tables lack engine settings. Only two smaller models have run.

**Baseline · Blocked** · [Open in the dashboard](../../index.html#req/npu/R3)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → IP-npu-R3 → [V-npu-R3](V-npu-R3.md)

Physical design · [software](PNR-software.md)

## Source and acceptance

[soc.md L23](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L23)

Review the [subsystem test](SS-FW.md) and [Blocked](V-npu-R3.md) for this requirement.

## 설계 기록 · 한 회로와 펌웨어로 여러 모델 실행

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → `npu/R3` → [검증 blocked](V-npu-R3.md)

## 판정할 조건

R4~R6의 모든 모델 형상을 동일 RTL 파라미터 및 동일 펌웨어 해시로 실행하고 모델별 정답과 대조한다.

## 출처

docs/design/soc.md:23

## 구현 기준선

`partial` · 공통 부팅과 레코드 실행은 축소 형상에서 확인했다. 정규 모델 두 개에서 엔진 설정이 없어 테이블 생성이 중단됐다.

- [rtl/soc/ctl_tile.sv L92](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/ctl_tile.sv#L92)
- [sw/ctl/play.c L66](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L66)
- [tools/soc/mktable.py L339](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/tools/soc/mktable.py#L339)

## 추적

[시험·증거·보류 사유](V-npu-R3.md) → [software · 별도 판정](PNR-software.md)
