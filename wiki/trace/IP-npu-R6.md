# Select the right blocks in a single scan

**Micro Architecture Planning** · [MA-VECTOR · Vector score and block selection](../microarchitecture/MA-VECTOR.md)

`IP-npu-R6` · [Guide](../guide.md) · [Design status](../../index.html)

Sweep the key spacing, dimensions, heads and selection count. Compare each ranked list with the reference.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R6)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → IP-npu-R6 → [V-npu-R6](V-npu-R6.md)

Physical design · [block_topk](PNR-block_topk.md)

## Source and acceptance

[soc.md L26](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L26)

Review the [subsystem test](SS-EXEC.md) and [Needs evidence](V-npu-R6.md) for this requirement.

## 설계 기록 · 인덱스 검색과 상위 블록 선택

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → `npu/R6` → [검증 gap](V-npu-R6.md)

## 판정할 조건

4~64헤드, 128·256차원, 키 간격 1·2·4·8·16, 선택 16~2048, 합·최대 방식에서 한 번의 스캔으로 토큰당 1~4개 목록을 정답과 대조한다.

## 출처

docs/design/soc.md:26

## 구현 기준선

`partial` · 점수 계산과 상위 선택은 있으나 데모의 일부 목록은 미리 주어진다.

- [rtl/vec/block_topk.sv L76](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/vec/block_topk.sv#L76)
- [rtl/vec/vec_score16.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/vec/vec_score16.sv#L21)

## 추적

[시험·증거·보류 사유](V-npu-R6.md) → [block_topk · accepted](PNR-block_topk.md)
