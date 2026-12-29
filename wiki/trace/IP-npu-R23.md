# Return the same result regardless of timing

**Micro Architecture Planning** · [MA-COHERENCE · Read-after-write ordering](../microarchitecture/MA-COHERENCE.md)

`IP-npu-R23` · [Guide](../guide.md) · [Design status](../../index.html)

Read back the latest committed write and compare results while changing delays, phase and stalls independently.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R23)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → IP-npu-R23 → [V-npu-R23](V-npu-R23.md)

Physical design · [system](PNR-system.md) · [software](PNR-software.md)

## Source and acceptance

[soc.md L39](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L39)

Review the [subsystem test](SS-FW.md) and [Needs evidence](V-npu-R23.md) for this requirement.

## 설계 기록 · 쓰기 완료 뒤 읽기와 반복 결정성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → `npu/R23` → [검증 gap](V-npu-R23.md)

## 판정할 조건

쓰기 ADD 후 시작한 읽기는 최신값을 반환해야 한다. 지연·위상·정지를 각각 독립 변경해 결과가 비트 단위로 같아야 한다.

## 출처

docs/design/soc.md:39

## 구현 기준선

`partial` · 메모리 중재와 레코드 순서 제어는 있다. 모든 경로의 ADD 가시성과 스텝 경계 처리는 미확인이다.

- [rtl/soc/mem_end.sv L97](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_end.sv#L97)
- [rtl/soc/mem_node.sv L149](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/soc/mem_node.sv#L149)
- [sw/ctl/play.c L278](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/sw/ctl/play.c#L278)

## 추적

[시험·증거·보류 사유](V-npu-R23.md) → [system · 별도 판정](PNR-system.md) / [software · 별도 판정](PNR-software.md)
