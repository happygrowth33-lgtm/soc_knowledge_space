# Avoid idle cycles between expert layers

**Micro Architecture Planning** · [MA-ISSUE · Tile issue schedule](../microarchitecture/MA-ISSUE.md)

`V-npu-R14` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

When the next layer record arrives 8.5 µs early, the controller must keep the expert engines running without a gap.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R14)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [IP-npu-R14](IP-npu-R14.md) → V-npu-R14

## Source and evidence

[soc.md L32](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L32)

Integration test · [NPU firmware](SS-FW.md)

### Physical targets

[software](PNR-software.md) · Separate scope

## 설계 기록 · 전문가 엔진의 제어 대기 방지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [npu/R14](IP-npu-R14.md) → V-npu-R14

**검증 기준선 · gap**

8.5 µs 선행 발행과 지연 도착 시의 대기 동작을 계수한 결과를 연결해야 합니다.

레이어 레코드가 8.5 µs 먼저 도착하면 레이어 경계 제어 유휴가 0사이클이고 지연 도착 시 오동작 없이 기다린다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[software · 별도 판정](PNR-software.md)
