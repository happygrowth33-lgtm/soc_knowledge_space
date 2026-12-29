# Keep every workload moving under mixed traffic

**Micro Architecture Planning** · [MA-MEM · Memory mesh arbitration](../microarchitecture/MA-MEM.md)

`V-sys-S36` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Run competing workloads for an extended period and measure service latency and starvation.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S36)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [IP-sys-S36](IP-sys-S36.md) → V-sys-S36

## Source and evidence

[soc.md L265](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L265) · [soc.md L270](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L270)

Integration test · [Product qualification](SS-QUAL.md)

### Physical targets

[system](PNR-system.md) · Separate scope

## 설계 기록 · 혼합 부하 QoS와 장시간 진행

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-QUAL](SS-QUAL.md) → [sys/S36](IP-sys-S36.md) → V-sys-S36

**검증 기준선 · gap**

시스템 서비스 기준과 과부하 시험의 관찰 구간 합의가 필요하다.

혼합 부하와 온도 제한을 단계적으로 바꾸며 요청자별 최장 대기, P99, 누락 및 중복을 장시간 집계한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[system · 별도 판정](PNR-system.md)
