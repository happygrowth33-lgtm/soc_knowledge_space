# Deliver activations and partial sums on time

**Micro Architecture Planning** · [MA-BRIDGE · Compute die bridge](../microarchitecture/MA-BRIDGE.md)

`V-npu-R13` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Check one 64 B packet per line per cycle, 128 activations per engine per cycle and 28 GB/s per stack to both dies.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R13)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [IP-npu-R13](IP-npu-R13.md) → V-npu-R13

## Source and evidence

[soc.md L31](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L31)

Integration test · [Memory traffic](SS-NOC.md)

### Physical targets

[system](PNR-system.md) · Separate scope

## 설계 기록 · 두 번째 평면의 활성값과 합계 전송

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [npu/R13](IP-npu-R13.md) → V-npu-R13

**검증 기준선 · gap**

컨트롤러 반환 경로와 모델 계산이 있습니다. 모든 스택에서 두 다이로 동시에 전송할 때의 속도가 필요합니다.

각 라인당 64 B 패킷 1개/사이클, 엔진당 활성값 128개/사이클, 각 스택에서 두 다이로 동시 28 GB/s, 요청당 필드 2개 이상을 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[system · 별도 판정](PNR-system.md)
