# Handle different attention shapes

**Micro Architecture Planning** · [MA-ATTN · Attention tile and KV buffering](../microarchitecture/MA-ATTN.md)

`IP-npu-R5` · [Guide](../guide.md) · [Design status](../../index.html)

Compare keys, values, head counts and block sizes at their limits against the reference attention calculation.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R5)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → IP-npu-R5 → [V-npu-R5](V-npu-R5.md)

Physical design · [attn_tile](PNR-attn_tile.md) · [attn_head](PNR-attn_head.md)

## Source and acceptance

[soc.md L25](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L25)

Review the [subsystem test](SS-EXEC.md) and [Needs evidence](V-npu-R5.md) for this requirement.

## 설계 기록 · 어텐션의 키·값·헤드·블록 형상

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → `npu/R5` → [검증 gap](V-npu-R5.md)

## 판정할 조건

키 64~1088, 값 64~1024, 헤드 1~16, 단위 1~128의 경계와 접근 유형별로 참조 attention에 일치해야 한다. 두 소스 및 플래시 적재도 포함한다.

## 출처

docs/design/soc.md:25

## 구현 기준선

`partial` · 타일과 KV 버퍼가 있다. 플래시 사전 적재와 두 소스 통합 softmax의 전체 경로는 미확인이다.

- [rtl/attn/attn_kvbuf.sv L59](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/attn/attn_kvbuf.sv#L59)
- [rtl/attn/attn_tile.sv L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/attn/attn_tile.sv#L129)

## 추적

[시험·증거·보류 사유](V-npu-R5.md) → [attn_tile · wires drawn](PNR-attn_tile.md) / [attn_head · accepted](PNR-attn_head.md)
