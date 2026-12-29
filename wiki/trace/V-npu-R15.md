# Keep attention tiles busy between jobs

**Micro Architecture Planning** · [MA-ISSUE · Tile issue schedule](../microarchitecture/MA-ISSUE.md)

`V-npu-R15` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

A record arriving 600 cycles early must allow a seamless handoff. Delays must never cause skipped or repeated jobs.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R15)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [IP-npu-R15](IP-npu-R15.md) → V-npu-R15

## Source and evidence

[soc.md L32](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L32)

Integration test · [NPU firmware](SS-FW.md)

### Physical targets

[attn_tile](PNR-attn_tile.md) · Wires drawn<br>[software](PNR-software.md) · Separate scope

## 설계 기록 · 어텐션 타일의 제어 대기 방지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [npu/R15](IP-npu-R15.md) → V-npu-R15

**검증 기준선 · gap**

600사이클 선행 발행과 늦은 레코드에 대한 타일의 유휴 사이클 측정이 필요합니다.

타일 레코드가 600사이클 선행하면 작업 사이 제어 유휴 0사이클이며 지연 시 작업을 중복하거나 건너뛰지 않는다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[attn_tile · wires drawn](PNR-attn_tile.md) / [software · 별도 판정](PNR-software.md)
