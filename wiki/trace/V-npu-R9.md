# Share memory bandwidth across tiles

**Micro Architecture Planning** · [MA-MEM · Memory mesh arbitration](../microarchitecture/MA-MEM.md)

`V-npu-R9` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Measure all 32 tiles with and without ring traffic. Check 64 B per cycle and 95% utilization with no ring load.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R9)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [IP-npu-R9](IP-npu-R9.md) → V-npu-R9

## Source and evidence

[soc.md L29](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L29)

Integration test · [Memory traffic](SS-NOC.md)

### Physical targets

[system](PNR-system.md) · Separate scope

## 설계 기록 · 메모리 평면의 동시 처리량

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [npu/R9](IP-npu-R9.md) → V-npu-R9

**검증 기준선 · gap**

포트 모델과 전체 RTL은 검증 범위가 다릅니다. 32개 타일과 링 부하별 처리량을 확인해야 합니다.

반 다이 32타일에서 링 부하 없이 동시 64 B/사이클 및 이용률 ≥95%를 확인한다. 링 최대·k_share 0에서 ≥40 GB/s, 목록 8개·32블록 선행 시 이용률 ≥93%다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[system · 별도 판정](PNR-system.md)
