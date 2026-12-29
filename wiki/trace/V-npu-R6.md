# Select the right blocks in a single scan

**Micro Architecture Planning** · [MA-VECTOR · Vector score and block selection](../microarchitecture/MA-VECTOR.md)

`V-npu-R6` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Sweep the key spacing, dimensions, heads and selection count. Compare each ranked list with the reference.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R6)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → [IP-npu-R6](IP-npu-R6.md) → V-npu-R6

## Source and evidence

[soc.md L26](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L26)

Integration test · [Expert and attention engines](SS-EXEC.md)

### Physical targets

[block_topk](PNR-block_topk.md) · Block accepted

## 설계 기록 · 인덱스 검색과 상위 블록 선택

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-EXEC](SS-EXEC.md) → [npu/R6](IP-npu-R6.md) → V-npu-R6

**검증 기준선 · gap**

헤드 수·목록 수·집계 방식 전체를 실제 키 스캔과 연결해 확인해야 합니다.

4~64헤드, 128·256차원, 키 간격 1·2·4·8·16, 선택 16~2048, 합·최대 방식에서 한 번의 스캔으로 토큰당 1~4개 목록을 정답과 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[block_topk · accepted](PNR-block_topk.md)
