# Transfer data both ways between compute dies

**Micro Architecture Planning** · [MA-BRIDGE · Compute die bridge](../microarchitecture/MA-BRIDGE.md)

`V-npu-R12` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Measure both directions together. Each direction needs 230 GB/s for 256 B words and 180 GB/s for 64 B packets.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R12)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [IP-npu-R12](IP-npu-R12.md) → V-npu-R12

## Source and evidence

[soc.md L31](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L31)

Integration test · [Memory traffic](SS-NOC.md)

### Physical targets

[system](PNR-system.md) · Separate scope

## 설계 기록 · 다이 간 양방향 브리지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [npu/R12](IP-npu-R12.md) → V-npu-R12

**검증 기준선 · gap**

패킷 전달과 손상 트래픽 재전송을 확인했습니다. 양방향 230·180 GB/s 동시 달성은 별도 측정 대상입니다.

두 계산 다이가 동시에 양방향 전송할 때 방향별 256 B 워드 ≥230 GB/s와 64 B 패킷 ≥180 GB/s를 만족한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[system · 별도 판정](PNR-system.md)
