# Handle different attention shapes

**Micro Architecture Planning** · [MA-ATTN · Attention tile and KV buffering](../microarchitecture/MA-ATTN.md)

`V-npu-R5` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare keys, values, head counts and block sizes at their limits against the reference attention calculation.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R5)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → [IP-npu-R5](IP-npu-R5.md) → V-npu-R5

## Source and evidence

[soc.md L25](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L25)

Integration test · [Expert and attention engines](SS-EXEC.md)

### Physical targets

[attn_tile](PNR-attn_tile.md) · Wires drawn<br>[attn_head](PNR-attn_head.md) · Block accepted

## 설계 기록 · 어텐션의 키·값·헤드·블록 형상

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → [npu/R5](IP-npu-R5.md) → V-npu-R5

**검증 기준선 · gap**

축소 모델 B도 기존 키 256·값 192 형상을 사용합니다. 전체 범위와 두 소스를 합친 softmax를 추가 확인해야 합니다.

키 64~1088, 값 64~1024, 헤드 1~16, 단위 1~128의 경계와 접근 유형별로 참조 attention에 일치해야 한다. 두 소스 및 플래시 적재도 포함한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[attn_tile · wires drawn](PNR-attn_tile.md) / [attn_head · accepted](PNR-attn_head.md)
