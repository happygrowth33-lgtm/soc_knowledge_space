# Return the same result regardless of timing

**Micro Architecture Planning** · [MA-COHERENCE · Read-after-write ordering](../microarchitecture/MA-COHERENCE.md)

`V-npu-R23` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Read back the latest committed write and compare results while changing delays, phase and stalls independently.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R23)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [IP-npu-R23](IP-npu-R23.md) → V-npu-R23

## Source and evidence

[soc.md L39](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L39)

Integration test · [NPU firmware](SS-FW.md)

### Physical targets

[system](PNR-system.md) · Separate scope<br>[software](PNR-software.md) · Separate scope

## 설계 기록 · 쓰기 완료 뒤 읽기와 반복 결정성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-FW](SS-FW.md) → [npu/R23](IP-npu-R23.md) → V-npu-R23

**검증 기준선 · gap**

참조 모델의 순서와 축소 실행을 확인했습니다. ADD 이후의 가시성과 위상·정지·지연을 독립 변경한 RTL 비트 비교가 남습니다.

쓰기 ADD 후 시작한 읽기는 최신값을 반환해야 한다. 지연·위상·정지를 각각 독립 변경해 결과가 비트 단위로 같아야 한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[system · 별도 판정](PNR-system.md) / [software · 별도 판정](PNR-software.md)
