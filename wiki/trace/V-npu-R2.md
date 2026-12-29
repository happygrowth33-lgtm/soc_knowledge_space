# Move HBM weights around the ring

**Micro Architecture Planning** · [MA-MEM · Memory mesh arbitration](../microarchitecture/MA-MEM.md) · [MA-WEIGHT · Expert weight delivery](../microarchitecture/MA-WEIGHT.md)

`V-npu-R2` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Measure both directions together and verify readback. The controller configuration needs at least 110 GB/s in each direction.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R2)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [IP-npu-R2](IP-npu-R2.md) → V-npu-R2

## Source and evidence

[soc.md L22](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L22)

Integration test · [Memory traffic](SS-NOC.md)

### Physical targets

[hbm_ctrl_ram](PNR-hbm_ctrl_ram.md) · Clock tree<br>[system](PNR-system.md) · Separate scope

## 설계 기록 · HBM에 둔 가중치 링

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [npu/R2](IP-npu-R2.md) → V-npu-R2

**검증 기준선 · gap**

단독 컨트롤러 수치로는 모든 링의 동시 양방향 대역폭과 쓰기 후 읽기를 판정할 수 없습니다.

모든 링 동시 부하에서 21단 단순 메모리의 상·하향 ≥193.3·192 GB/s, 컨트롤러 연결 시 양방향 각각 ≥110 GB/s와 쓰기 뒤 읽기 일치를 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[hbm_ctrl_ram · clock tree](PNR-hbm_ctrl_ram.md) / [system · 별도 판정](PNR-system.md)
