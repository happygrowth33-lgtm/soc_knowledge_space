# Sustain simultaneous HBM reads and writes

**Micro Architecture Planning** · [MA-MEM · Memory mesh arbitration](../microarchitecture/MA-MEM.md)

`V-npu-R11` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

In one interval, reach 200 GB/s of reads and 60 GB/s of writes through the 30-stage memory model.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/npu/R11)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [IP-npu-R11](IP-npu-R11.md) → V-npu-R11

## Source and evidence

[soc.md L30](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/soc.md#L30)

Integration test · [Memory traffic](SS-NOC.md)

### Physical targets

[system](PNR-system.md) · Separate scope

## 설계 기록 · 포트의 읽기·쓰기 동시 처리량

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-04](ARD-04.md) → [SOC-04](SOC-04.md) → [SS-NOC](SS-NOC.md) → [npu/R11](IP-npu-R11.md) → V-npu-R11

**검증 기준선 · gap**

컨트롤러 단독 기준입니다. 30단 레지스터와 단순 메모리 조건에서 200 GB/s 읽기 중 60 GB/s 쓰기를 측정해야 합니다.

단순 HBM을 각 방향 30단으로 연결하고 같은 구간에 읽기 ≥200 GB/s와 쓰기 ≥60 GB/s를 동시 달성한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[system · 별도 판정](PNR-system.md)
