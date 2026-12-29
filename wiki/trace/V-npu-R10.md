# Keep the slowest block reads within budget

**Micro Architecture Planning** · [MA-MEM · Memory mesh arbitration](../microarchitecture/MA-MEM.md)

`V-npu-R10` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

For a 4 KiB return, the 99th percentile may take up to 600 cycles for attention, 400 for matrix work and 1,800 at peak ring contention.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R10)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [IP-npu-R10](IP-npu-R10.md) → V-npu-R10

## Source and evidence

[soc.md L29](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L29)

Integration test · [Memory traffic](SS-NOC.md)

### Physical targets

[system](PNR-system.md) · Separate scope

## 설계 기록 · 블록 반환 지연의 99백분위수

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [npu/R10](IP-npu-R10.md) → V-npu-R10

**검증 기준선 · gap**

어텐션·행렬·링 경합별 4 KiB 블록의 99백분위 지연 분포가 필요합니다.

4 KiB 반환 지연의 99백분위수는 어텐션 ≤600, 행렬 ≤400, 최대 링 경합 ≤1800사이클이다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[system · 별도 판정](PNR-system.md)
